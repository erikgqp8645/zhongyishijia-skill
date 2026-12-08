#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""route_formula_query.py — 给药途径类主题方剂检索 (泡脚/洗浴/熨法/外洗…)

适用提问形态:「泡脚的方剂有哪些」「香港脚的外洗方」「熨法的方子有哪些」

与既有脚本的分工 (粒度不同, 不要混用):
  external_formula_query.py → zysjyj 方剂层, 病机 × 给药途径 (行级 AND, 单首方为语义单元)
  composite_query.py        → zysjllsj 临床理论层, 病机 × 部位 (邻近窗口)
  本脚本                   → 给药途径主题方剂, 两层合一。覆盖「方名在方剂表查不到,
                              但正文里有完整组成」这一形态 —— 泡脚类在方剂表的
                              MingCheng 精确命中仅 3 首, 主体在 zysjllsj 的病种条目里。

关键规则 (每条对应一个真实踩坑):
  1) 主语料往往不在方剂表 —— 必须双源检索, 只查方剂表会漏掉主体。
  2) 不要用正则从古文正文里直接抽方名 —— 「揭筛为散」「每服五十丸」会被当方名
     (实测单条目产出 3000+ 假方名)。改用「切句 + 上下文回溯 + 药味括号信号」,
     再用 zysjyj 的 MingCheng 全集做白名单过滤。
  3) 方名反查必须 title 全等 —— 子串匹配会被家族方污染 (老锅铁律)。
  4) 给药途径词在同批文献里既是治法也是禁忌 —— 「不得冷水洗脚」是护理禁忌不是方。
     靠「窗口内有无组成信号」区分, 无信号者归入医嘱/将息法另列。
  5) 同名方多版本必须并陈 —— 矾石汤 3 版 / 豉汤 6 版 / 椒汤 2 版, 不静默只取一条。
  6) 编码 —— macOS sqlite3 默认 text_factory=str 已自动解码, 不要手动 decode,
     也不要把查询参数 encode('gbk') 再传 (会 0 命中)。见 references/known_pitfalls.md。

用法:
    python3 scripts/route_formula_query.py --topic 香港脚 脚气
    python3 scripts/route_formula_query.py --topic 香港脚 --route 淋渫 洗脚 浸足
    python3 scripts/route_formula_query.py --topic 泡脚 --route 泡脚 洗足 --json
    python3 scripts/route_formula_query.py --verify 矾石汤 豉汤 椒汤
"""

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    from _sqlite_utils import find_sqlite_path
except Exception:  # pragma: no cover - 独立部署时兜底
    def find_sqlite_path(sqlite_arg=None):
        cands = []
        if sqlite_arg:
            cands.append(Path(sqlite_arg))
        cands += [
            Path.home() / ".cache" / "zhongyishijia" / "20120413mssql.sqlite",
            SKILL_ROOT / "references" / "external" / "zysj.db",
            SKILL_ROOT / "references" / "raw" / "20120413mssql.sqlite",
        ]
        for c in cands:
            if c.exists() and c.is_file():
                return c
        raise FileNotFoundError("找不到 SQLite")


# ── 给药途径词表 (库内实作, 含古称) ───────────────────────────────
ROUTE_WORDS = {
    "洗浴": ["洗脚", "洗足", "汤洗脚", "淋洗", "淋渫", "濯足", "浣足", "洗之",
             "洗浴", "浴足", "浴脚", "足浴", "脚浴", "温浴", "外洗"],
    "浸法": ["浸脚", "浸足", "渍足", "温浸足", "泡脚", "泡足", "浸之"],
    "熨法": ["熨足", "熨脚", "熨之", "揉熨", "热手摩"],
    "熏法": ["熏足", "燻足", "蒸法", "熏洗", "燻洗"],
    "灌敷": ["灌足", "敷足", "踏蘸", "踏木", "敷足心", "温浸"],
}

# 组内 OR。--route 传入的词会并入这些组。
# 注意: 不含单字泛化词 (洗/浸/浴/泡…)。单字会命中「洗药」「浸剂」等无关语境,
# 把命中率稀释到无法收敛; 需要宽搜时用 --route 显式补词。
ROUTE_ALL = sorted({w for ws in ROUTE_WORDS.values() for w in ws})

# 组成信号: 括号药味 / 剂量 / 炮制 —— 用来判断窗口里到底有没有方子
DRUG_PAREN = re.compile(r"[一-龥]{1,8}[（(][^）)]{1,24}[）)]")
COMPOSE_SIGNAL = re.compile(
    r"(为末|为散|为细末|研末|和匀|共为|锉|咀|各等分|各[一二三四五六七八九十两钱分克]"
    r"|上[一二三四五六七八九十两钱分克]+|上各|[一二三四五六七八九十两钱分克]+(钱|两|分|克))"
)
# 功能性方剂标题 (库里常以「宜淋渫方」「洗方」开头而非方名)
FUNC_HEADING = re.compile(
    r"(宜淋渫方|淋渫方|又洗方|洗方|外洗方|浸脚方|熨法方|泡脚方|足浴方|淋洗方|敷方)"
)
# 剂型后缀 —— 方名的稳定标志 (汤/散/丸/膏/煎/饮/方/丹/膏/贴/散剂)
DOSE_FORM = re.compile(r"(汤|散|丸|膏|煎|饮|方|丹|粉|锭|条|饼|膏贴|洗剂)$")
# 明显不是方名的词组 (兜底白名单)
NOT_A_NAME = re.compile(
    r"(捣筛为散|捣罗为散|捣为散|为末|为细末|研为末|炼蜜|酒糊|蜜和|上锉|宜服此方"
    r"|不思饮|不能饮|不欲饮|于本方|每服|渐加至|一方|又方|治之|同之|加减)"
)

# 护理禁忌/将息法的特征词 (含禁忌语气且无组成信号)
CONTRAINDICATION = re.compile(
    r"(不得|不可|勿|忌|不宜|切忌|不可骤洗|禁)"
)


def load_titles(conn):
    """方剂表 MingCheng 全集 —— 当白名单用, 顺便支持精确 title 反查。

    只取 TypeID=39 (方剂条目)。TypeID=40 是单味药 (《中国药典》/《中华本草》/
    《全国中草药汇编》/《*辞典》), 18,295 条 —— 若并入白名单, 「升麻」「川芎」
    「槟榔」这类药名会被当成方名误报 (实测 --topic 香港脚 会输出这三个)。
    """
    return {r[0] for r in conn.execute(
        "SELECT DISTINCT MingCheng FROM zysjyj "
        "WHERE MingCheng IS NOT NULL AND TypeID = 39") if r[0]}


def split_sentences(body):
    """按 。!?; 与换行切句, 保留分隔符以便回溯拼接。"""
    if not body:
        return []
    parts = re.split(r"(?<=[。！？；\n])", body)
    return [p for p in parts if p and p.strip()]


def windows(body, route_words, back=6, forward=2):
    """定位含给药途径动词的句, 向前回溯 back 句 / 向后取 forward 句。"""
    sents = split_sentences(body)
    out = []
    for i, s in enumerate(sents):
        if any(w in s for w in route_words):
            lo = max(0, i - back)
            hi = min(len(sents), i + forward + 1)
            out.append((i, sents[lo:hi]))
    return out


def candidate_names(window_text):
    """从窗口里取方名候选。

    两种可靠来源:
      A) 药味括号串前的引头 —— 药味括号是古方组成的稳定标志
      B) 功能性标题 (宜淋渫方 / 洗方 …)
    不用「方名后缀正则」直接扫全文, 那是假阳性重灾区。
    """
    names = []
    for m in DRUG_PAREN.finditer(window_text):
        head = window_text[:m.start()]
        head = re.split(r"[。！？；\n]", head)[-1]
        head = re.sub(r"^(?:又|宜|用|上|治|服|及|与|和|共)+\s*", "", head.strip())
        head = re.sub(r"[^一-龥]", "", head)
        # 方名紧贴第一个药味括号 —— 从长到短枚举全部后缀候选,
        # 由 pick_name() 拿方剂表白名单来定夺 (短名先试会误取到药名片段)
        for L in range(min(10, len(head)), 1, -1):
            cand = head[-L:]
            if not NOT_A_NAME.search(cand):
                names.append(cand)
    for m in FUNC_HEADING.finditer(window_text):
        names.append(m.group(1))
    return names


def pick_name(cands, titles):
    """在候选里选方名。

    候选按「长 → 短」枚举 (长名在前)。策略:
      1) 精确命中方剂表 MingCheng 全集的优先 —— 白名单是唯一可靠依据
      2) 否则取最长且不像服法短语的那个
    """
    if not cands:
        return None
    for c in cands:
        if c in titles:
            return c
    for c in cands:
        if NOT_A_NAME.search(c):
            continue
        # 无剂型后缀且长度 <= 3 的候选, 很可能是药名 (升麻/川芎/槟榔) 而非方名
        if len(c) <= 3 and not DOSE_FORM.search(c):
            continue
        return c
    return None


def fetch_formula(conn, name, titles):
    """按 title 全等反查方剂表 —— 返回全部版本。

    二次过滤: 方名不含剂型后缀 (汤/散/丸/膏/煎/饮/方…) 且来源是本草/药典类
    (《中国药典》《中华本草》《全国中草药汇编》《*辞典》) 的, 判为单味药条目,
    不作为「方剂」输出 —— 否则「白蔹」「升麻」会混进泡脚方清单。
    """
    if name not in titles:
        return []
    cols = ["ID", "MingCheng", "ZhaiLu", "LaiYuan", "GongNengZZ",
            "ChuFang", "YongFaYL", "ZaiPei", "ZhuYi"]
    rows = conn.execute(
        f"SELECT {', '.join(cols)} FROM zysjyj WHERE MingCheng = ? ORDER BY ID", (name,)
    ).fetchall()
    out = []
    for r in rows:
        d = dict(zip(cols, r))
        zl = d.get("ZhaiLu") or ""
        herb_book = any(k in zl for k in ("药典", "中华本草", "中草药汇编", "辞典", "本草"))
        if herb_book and not DOSE_FORM.search(d.get("MingCheng") or ""):
            continue          # 单味药条目, 跳过
        out.append(d)
    return out


def query_topic(conn, topics, route_words, back, titles):
    """主题条目检索 (zysjllsj BiaoTi 含主题词) + 窗口提取。"""
    clauses = " OR ".join(["BiaoTi LIKE ?"] * len(topics))
    rows = conn.execute(
        f"SELECT ID, BiaoTi, NeiRong FROM zysjllsj WHERE {clauses} "
        "ORDER BY length(NeiRong) DESC",
        tuple(f"%{t}%" for t in topics),
    ).fetchall()

    found = []
    seen = set()
    scanned = 0
    for rid, title, body in rows:
        if not body:
            continue
        scanned += 1
        for idx, win in windows(body, route_words, back=back):
            wtext = "".join(win)
            key = re.sub(r"\s+", "", wtext)[:100]
            if key in seen:
                continue
            seen.add(key)
            has_compose = bool(COMPOSE_SIGNAL.search(wtext)) or len(DRUG_PAREN.findall(wtext)) >= 2
            cands = candidate_names(wtext)
            name = pick_name(cands, titles)
            found.append({
                "rid": rid,
                "title": title,
                "is_formula": has_compose,
                "name": name,
                "in_formula_table": bool(name and name in titles),
                "context": wtext.strip(),
            })
    return scanned, found


def zhailu_for(conn, rid):
    r = conn.execute("SELECT ZhaiLu FROM zysjzhsj WHERE ID = ?", (rid,)).fetchone()
    return r[0] if r and r[0] else None


def main(argv):
    ap = argparse.ArgumentParser(
        description="给药途径类主题方剂检索 (泡脚/洗浴/熨法/外洗…)")
    ap.add_argument("--topic", nargs="+", metavar="KW",
                    help="主题/病名关键词 (如 香港脚 脚气), 搜 zysjllsj 标题")
    ap.add_argument("--route", nargs="+", metavar="KW",
                    help="给药途径词 (如 淋渫 洗脚 浸足), 默认全词表")
    ap.add_argument("--back", type=int, default=6,
                    help="向前回溯句数 (方名/组成常在动词句之前)")
    ap.add_argument("--top", type=int, default=40, help="最多输出方块数")
    ap.add_argument("--verify", nargs="+", metavar="NAME",
                    help="只做方剂表精确 title 反查, 列出全部版本")
    ap.add_argument("--sqlite", help="显式指定 zysj.db 路径")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args(argv[1:])

    if not (args.topic or args.verify):
        ap.print_help()
        return 1

    try:
        db_path = find_sqlite_path(args.sqlite)
    except FileNotFoundError as exc:
        print(f"FAIL: 找不到 SQLite。{exc}")
        return 1

    conn = sqlite3.connect(db_path)          # 默认 text_factory=str, 已自动解码
    titles = load_titles(conn)

    payload = {"db": str(db_path), "formula_titles": len(titles)}

    # ── --verify: 方剂表精确 title 反查 (老锅铁律: 全等, 非子串) ──
    if args.verify:
        out = []
        for name in args.verify:
            versions = fetch_formula(conn, name, titles)
            out.append({
                "name": name,
                "version_count": len(versions),
                "exact_match": bool(versions),
                "versions": versions,
            })
        payload["verified"] = out
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            conn.close()
            return 0
        print(f"方剂表 MingCheng 白名单 (TypeID=39 方剂条目, 已排除单味药): {len(titles)} 条")
        for item in out:
            if not item["exact_match"]:
                print(f"\n— {item['name']}  → 方剂表 0 条精确命中 (可能只存在于 zysjllsj 正文)")
                continue
            print(f"\n— {item['name']}  [{item['version_count']} 个版本]")
            for v in item["versions"]:
                print(f"   · ID={v['ID']}  出处: {v['ZhaiLu'] or v['LaiYuan'] or '未考'}")
                print(f"     主治: {(v['GongNengZZ'] or '')[:160]}")
                if v["ChuFang"]:
                    print(f"     组成: {v['ChuFang'][:200]}")
                if v["YongFaYL"]:
                    print(f"     用法: {v['YongFaYL'][:200]}")
        conn.close()
        return 0

    route_words = list(args.route) if args.route else list(ROUTE_ALL)
    scanned, found = query_topic(conn, args.topic, route_words, args.back, titles)

    formulas = [f for f in found if f["is_formula"]]
    advice = [f for f in found if not f["is_formula"]]
    names = sorted({f["name"] for f in formulas if f["name"]})

    # 给每个方名补齐方剂表版本
    resolved = []
    for name in names:
        versions = fetch_formula(conn, name, titles)
        resolved.append({"name": name, "version_count": len(versions), "versions": versions})

    payload.update({
        "topic": args.topic,
        "route_words": route_words,
        "scanned_entries": scanned,
        "blocks_total": len(found),
        "formula_blocks": len(formulas),
        "advice_blocks": len(advice),
        "distinct_names": len(names),
        "names": resolved,
        "blocks": formulas[: args.top],
        "advice": advice[: args.top],
    })

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        conn.close()
        return 0

    print(f"数据库: {db_path}")
    print(f"方剂表 MingCheng 白名单 (TypeID=39 方剂条目, 已排除单味药): {len(titles)} 条")
    print(f"主题条目扫描: {scanned} 条 (BiaoTi 含 {'/'.join(args.topic)})")
    print(f"给药途径词: {len(route_words)} 个 → {route_words[:10]}{'...' if len(route_words) > 10 else ''}")
    print(f"命中方块: {len(found)} (成方 {len(formulas)} / 医嘱·将息法 {len(advice)})")
    print(f"去重方名: {len(names)}\n")

    print("=== 方剂表可核 (title 全等) ===")
    for item in resolved:
        if not item["versions"]:
            continue
        print(f"\n— {item['name']}  [{item['version_count']} 个版本]")
        for v in item["versions"]:
            print(f"   · ID={v['ID']}  出处: {v['ZhaiLu'] or v['LaiYuan'] or '未考'}")
            print(f"     主治: {(v['GongNengZZ'] or '')[:150]}")
            if v["ChuFang"]:
                print(f"     组成: {v['ChuFang'][:220]}")
            if v["YongFaYL"]:
                print(f"     用法: {v['YongFaYL'][:220]}")

    only_llsj = [n for n in names if n not in titles]
    if only_llsj:
        print(f"\n=== 仅见于 zysjllsj 正文 (方剂表无条目) ===\n  {' / '.join(only_llsj)}")

    print("\n=== 正文层方块 (含原文) ===")
    for f in formulas[: args.top]:
        zl = zhailu_for(conn, f["rid"])
        print(f"\n— {f['name'] or '(未识别方名)'}  ← zysjllsj:{f['rid']}「{f['title']}」"
              f"{'  出处: ' + zl if zl else ''}")
        print(f"   {f['context'][:600]}")

    print("\n=== 医嘱 / 将息法 (含途径词但无组成信号, 不是方剂) ===")
    for f in advice[: args.top]:
        print(f"\n— zysjllsj:{f['rid']}「{f['title']}」")
        print(f"   {f['context'][:400]}")

    conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
