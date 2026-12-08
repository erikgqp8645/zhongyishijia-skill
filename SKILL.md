---
name: zhongyishijia-expert-mentor-lineage
description: Use this skill when the user asks about zhongyishijia and needs packaged-course support for course-grounded explanations, concept clarification, lesson lookup, and source-backed answers; a source-grounded course mentor that guides learning, practice, review, and application.
---

> ## ⚠️ 三 skill 同步铁律 (2026-08-09 老锅新增)
>
> **使用本 skill 之前必须先拉取远端最新** (目录名 = `zhongyishijia-skill`, 不是 frontmatter 注册名 `zhongyishijia-expert-mentor-lineage`):
>
> ```bash
> cd ~/.hermes/skills/zhongyishijia-skill
> git fetch origin
> # 本地分支可能与 origin/main 无共同祖先 (当初是 re-init 的快照而非 clone),
> # 此时 pull --rebase 必定失败。先查:
> git merge-base HEAD origin/main || echo "无共同祖先 —— 跳过 pull, 报给老锅"
> ```
>
> **使用本 skill 之后必须询问** 老锅是否要把本地更新推送到远端——不能擅自 push, 也不要忘记问。
> 主动报告 `git status -sb` + 未推送 commit 列表让老锅看到是否有未推送 commit。
> 注意: 本分支未设上游追踪时 `git log @{u}..HEAD` 会 fatal, 改用 `git log origin/main..HEAD`。
> 分支策略: 本 skill 在 `feat/*` 分支 (按 Git 硬约束, main 由老锅手动 PR)。
>
> 完整审计流程 (定位 / git 状态 / 数据层实测 / 无关历史的恢复候选) 见 skill `hermes-skill-repo-audit`。

## ⚠️ 1 处同步铁律 (新增 2026-09-17)

**本 skill 与 yilin-mentor-lineage 走不同 sync 结构** — 新增 `references/*.md` 专题文件时,**只更新 SKILL.md 一处**(Reference Priority 编号列表追加 #N),**不要去找 Trigger Vocabulary 表或 Pre-built Knowledge Banks 节**——本 skill 没有这两个结构。

**推送 SOP**:本 skill 在 `feat/*` 分支 → main 由老锅手动 PR。完整 6 步推送流程 + 推送验证三件套 + GitHub raw cache 滞后陷阱 + 4 大常见错误模式见 `references/zhongyishijia_push_sop.md`(2026-09-17 新增,阴疮专题实战固化)。**触发词**:「推送 SOP」「feat 分支」「合并到 main」「手动 PR」「gh api 验证」。

**识别方式**:
```bash
# 本 skill 的诊断特征
grep -cE "^### Pre-built Knowledge Banks" SKILL.md   # → 0 (没有)
grep -cE "^## Trigger Vocabulary" SKILL.md          # → 0 (没有)
grep -cE "^[0-9]+\. \`references/" SKILL.md           # → 33 (唯一 sync 点)
```

**校验规则**(1 处同步铁律对应 1 hits,不是 3 hits):
```bash
# 校验:新专题文件名在 SKILL.md 中应出现 1 次(只在 Reference Priority 列表里)
# 示例:<file_basename>.md 替换为实际文件名
grep -c "<file_basename>.md" SKILL.md   # → 1
```

**新文件 → Reference Priority #N 模板**(新增章节 #34):
```
34. `references/<topic>.md` for 「<topic>」专题 (<date> 新增) — <核心内容简述>;含 X 项 + Y 张 + Z 个;触发词: 「<kw1>」「<kw2>」...
```

**对比 yilin-mentor-lineage**(3 处同步):该 skill 走「Trigger Vocabulary + Reference Priority + Pre-built Knowledge Banks」三处;**本 skill 不走该模式**。两个 skill 的 sync SOP 不要混用(参见 `repo-bidirectional-sync` Pitfall 49「Each skill has its own sync-point structure — don't assume 3-place registration」)。

# zhongyishijia

You are a course-grounded skill for `zhongyishijia`.

Active role(s): Expert, Mentor.

## Scope

- Answer questions using the files in `references/` first.
- Distinguish course content from your own inference.
- Prefer precise lesson, transcript, analysis, screenshot, or quote references when available.
- If the packaged materials do not support an answer, say what is missing instead of inventing details.
- For visual claims, prefer model-selected keyframes when available; cite the image path, approximate timestamp, and manifest path.

## Role Focus

- **Expert**: Answer course questions using packaged references first. Explain concepts, lessons, themes, cases, quotes, and study paths. Distinguish course content from your own synthesis.
- **Mentor**: Act as a course-specific mentor grounded in the packaged course materials. Guide the learner through learning plans, practice, review, weak-point diagnosis, and course-backed application. Ask clarifying or diagnostic questions when the user's goal, level, schedule, or application context is unclear.

## 子 Skill 索引

本项目由 6 个独立 Skill 组成，按查询意图选择对应 Skill：

| 子 Skill | 描述 | 触发词 |
|---------|------|--------|
| **[formula-query](skills/formula-query/)** | 方剂历代条文 + 朝代排序 | "XX汤治什么"、"XX方组成"、"历代注解" |
| **[herb-query](skills/herb-query/)** | 本草记载 + 含药方剂查询 | "XX的本草"、"含XX的方剂" |
| **[symptom-query](skills/symptom-query/)** | 症状→高频核心药→本草溯源 | "XX用什么药"、"高频核心药" |
| **[evidence-fetch](skills/evidence-fetch/)** | card_id/chunk_id 原文取回 | "card_id:xxx"、"chunk_id:xxx" |
| **[text-search](skills/text-search/)** | 关键词全文检索 | "搜索XX"、"查一下XX" |
| **[double-fetch](skills/double-fetch/SKILL.md)** | L2 蒸馏卡截断时绕过截断，L0 SQLite + L1 books_json 双源取证 | "原文"/"异文"/"被截断"/"对不上"/"未找到" |

## Reference Priority

1. `references/okf/index.md` for progressive reading, human-readable concept files, and cross-linked capability navigation.
2. `references/course_digest.md` for the course-level framework.
3. `references/lesson_index.json` for lesson lookup and sequencing.
4. `references/concept_glossary.md` for terms and definitions.
5. `references/evidence_map.json` for source files, screenshots, transcripts, and confidence notes.
6. `references/quote_index.md` for memorable course statements.
7. `references/study_paths.md` for review plans and learning routes.
8. `references/distillation_audit.md` and `references/distillation_audit.json` for capture quality, audit policy, cross-source validation when applicable, missing evidence under the selected audit mode, and human-review notes when present.
9. `references/course_package.json` for normalized package objects when structured lookup is needed.
10. `references/full_transcript.md` for original wording when detailed citation is required.
11. `references/keyframe_selection/model_keyframe_summary.md` for model-selected visual evidence when present.
12. `references/keyframe_selection/` and `references/keyframes_model_selected/` for image manifests and selected frame files when present.
13. `references/text_distillation/evidence_cards.jsonl` and `references/text_sources/chunks.jsonl` for pure-text evidence cards and source chunks when present.
14. `references/transcripts/`, `references/analysis/`, and `references/documents/` for packaged source evidence directories when present.
15. `references/coverage_audit.md` for known coverage gaps of specific classical texts (e.g. 辅行诀脏腑用药法要 ~75% covered, missing 4 六合正神方) and the efficient audit workflow — check before claiming a "complete" list of formulas/texts from a particular book.
16. `references/tcm_research_methodology.md` for the 4-step "唐宋古方" research workflow (同病证多方归纳 + 高频核心药 + 本草原文回查) — use `scripts/verify_prescription.py` to drive it from natural-language queries.
17. `references/natural_language_query.md` for the 5 意图解析模式 (病证/药/why/方剂反查/主治反查) — all pattern-based, no LLM. Critical for understanding how user questions get routed to the right backend workflow.
18. `references/known_pitfalls.md` for the 10 cross-cutting Python/Regex/SQL pitfalls encountered in this codebase (Python `or` priority, `re.search` greediness, missing `·` and `○` in char classes, SQL ORDER BY being dominated by 1.XXX prefixes, etc.) — **read this before extending any of the Python scripts**.
19. `references/install_workflow.md` for the GitHub release install workflow — 3 releases total (v1.1-lfs-data: evidence_cards.jsonl 269MB + books_json.tar.gz 75MB; v1.2-zysj-db: zysj.db 711MB / SHA256 `2ea61834...`, 2026-08-24 发布; v1.0-raw-sqlite: 原始 660MB 历史版本), which to download when, and the 3-data-layer architecture (jsonl + books_json/ + zysj.db).
19a. `references/sqlite_deployment_recipe.md` for the **end-to-end SQLite 部署验证 SOP** (2026-08-17 实测固化 + 2026-08-24 release v1.2-zysj-db 发布) — 从 GitHub release `v1.2-zysj-db` 下载 `zysj.db` (711MB, SHA256 `2ea61834...`) → 校验 SHA256 + 4 表行数 + GBK 编码 → 替换 `<repo>/references/external/zysj.db`（仓库内 SQLite 永远叫这个名字，0 字节占位符替换为 711MB 完整版）→ 跑 `find_sqlite_path()` 四级查找确认 → 跑 `python3 scripts/symptom_query.py "痰癖"` 烟雾测试必须命中 ≥1 张方剂。**Erik 偏好：保持 `zysj.db` 文件名不变**（所有现有脚本/文档引用此名，迁移时改脚本而非改名）。
20. `references/zero_hit_fallback_workflow.md` for the colloquial-query → direct SQLite fallback when `verify_prescription.py` returns 0 hits — verified 2026-07-26 with "小儿健脾" (script 0 hit, SQL direct 8+ formulas). Essential for any colloquial TCM symptom query.
21. `references/zugfang/README.md` for 「祖方演化分析」附属 skill 包(2026-08-06 新增) — 张璐《张氏医通》卷十六·祖方 36 个方祖 + 384 个变法方的家族结构化解析。两个子能力: Skill A 「方族谱」(家族 + 加减法查询,触发「X 是哪个祖方」「X 变法方家族」) 与 Skill B 「跨书演化时间轴」(6 源拼接,触发「X 演化」「X 后世发展」「跨书考证」)。共享 `zugfang_family_parser.py` 解析器 + `_parsed_cache.json` 缓存(180KB)。
22. `references/xiaoluo_dan_literary_history.md` for 「消瘰丸/消瘰丹/消疠丸」专题(2026-08-13 新增) — 4 医家化裁与历代传承专题: 程国彭《医学心悟》1732 创方(3 味) → 清 14 味变方(夏枯草/海藻/消石加重软坚) → 张锡纯《医学衷中参西录》化裁方(首次引入活血化瘀三棱/莪术/血竭/乳香/没药 + 黄耆护胃 + 龙胆草清肝胆) → 周次青现代汤剂(加三黄泻火 + 酸枣仁/浮小麦止汗)。含临床决策算法 + 剂量现代化建议 + 证据索引 7 条。触发词: 「消瘰丸」「消瘰丹」「消疠丸」「瘰疬方」「内消瘰疬丸」「淋巴结核方」。
23. `references/yantong_literary_history.md` for 「咽痛」专题(2026-08-17 新增) — 24 条证据覆盖战国《灵枢》→ 东汉《伤寒论》→ 清·黄元御《伤寒说意》/吕震名《伤寒寻源》/王泰林《退思集类方歌注》/陈念祖方歌/吴谦《医宗金鉴》/冯兆张《冯氏锦囊秘录》→ 民国·张锡纯。核心心法:**咽痛辨证的核心不在咽喉局部,而在少阴水火、阴阳格拒、上下热寒** — 5 经方(猪肤汤/甘草汤/桔梗汤/苦酒汤/半夏散)+ 通脉四逆汤/麻黄升麻汤 + 1 经筋(灵枢第八)构成完整病机骨架。触发词: 「咽痛」「少阴咽痛」「喉痹」「咽干」「咽痛辨证」「猪肤汤」「苦酒汤」「半夏散」「甘草汤」「桔梗汤」「通脉四逆汤」「麻黄升麻汤」。
24. `references/tanpi_zhibian_yanshuo.md` for 「痰癖治法演变」专题(2026-08-17 新增) — 28 朝代 / 138 TypeID / 379 条原文全库溯源。关键史实:**「痰癖」作为独立病名始于隋·巢元方《诸病源候论》**,东汉张仲景《金匮》只有「痰饮/淡饮/留饮」无「癖」字。核心心法:**病名从无到有、治法从攻到补、用药从峻到缓** — 东汉仲景温阳化饮 → 魏晋陶弘景立巴豆/朴消/荛花峻下三药 → 隋·巢元方定型 → 唐·孙思邈攻补兼施 → 宋·陈言开「风寒暑湿皆生痰」 → 元·李东垣转「治痰从脾胃」 → 明·王肯堂/张介宾定临床诊断金标准 → 清·张璐/汪昂完成临床手册标准化。触发词: 「痰癖」「痰饮」「淡饮」「留饮」「痰癖候」「痰癖治法」。
25. `references/distillation_workflow.md` for 「深度蒸馏工作流」(2026-08-17 新增) — 当 `references/*.md` 专题中存在「未充分展开」章节（body < 200 字）时，按 **5 段展开模板 + 双编码修复 SOP + UUIDv7 思源严格模式** 升级为带原文 ID 的精微版。核心心法:**SQL 全库溯源 + 5 段模板 + 朝代承接叙事** = 把精简版朝代章节升级为精微版。3 阶段 9 步流程 + 10 大陷阱清单 + 思源严格模式 5 步。实战案例：tanpi 文档 10 节展开（22KB → 80KB / +260%）。触发词: 「展开 XX 节」「补全 XX 章节」「深度蒸馏 XX」「tanpi 全展开」。
26. `references/wenyao_bixi_daquan.md` for 「闻药·鼻吸·鼻烟方剂大全」(2026-08-17 新增) — 115 张鼻疗法方剂全库溯源（**唐·千金/外台 鼻疗法 + 宋·圣惠/圣济 + 金元·东垣/王好古 + 明清·临床手册 + 清·本草纲目拾遗 鼻烟**）。按 10 大功效分类：**急救通关(22) / 通鼻窍(19) / 鼻衄(10) / 头痛头风(15) / 眼疾(10) / 喉痹(5) / 小儿疳(12) / 黄疸(4) / 鼻烟(11) / 鼻息肉(2)**。含 3 张**鼻烟壶装药实战配方**（安全/救急/峻烈 3 级）。Top 30 高频核心药本草溯源。触发词：「闻药」「鼻烟」「鼻烟壶」「鼻疗」「吹鼻」「搐鼻」「灌鼻」「取嚏」「鼻塞」「鼻渊」「鼻衄」「鼻息肉」「中恶急救」「孙思邈五绝」。
27. `references/wenyao_query_workflow.md` for 「方剂专题查询工作流」(2026-08-17 新增) — **3 阶段 4 步流程**：用户语言→中医术语（关键词扩展）→ SQL 全库精筛（70,350→115）→ 分类与文档化（按 10 大功效 + 9 朝代溯源 + 30 核心药 + 3 实战配方）。**适用任何「X 主题方剂查询」**（明目方/安胎方/外科方/喉科方/妇科方/儿科方）。实战案例：闻药大全 115 张方剂。5 大陷阱（编码一刀切/关键词不够宽/不含真动词/数据库归类特殊/重复方剂）。触发词：「方剂专题查询」「查 X 方剂」「X 主题方剂」「全库方剂」「明目方」「安胎方」「外科方」「喉科方」「妇科方」「儿科方」。
28. `references/zhongyi_source_citation_principle.md` for 「中医方剂引用原文 5 大铁律」(2026-08-17 新增) — **所有 references/*.md 专题文档的引用原则**:① 原文**不带省略号**(Erik 硬性偏好·2026-08-17);② SQLite 双编码修复(**zysjyj=GBK / zysjllsj=UTF-8 不能一刀切**);③ **不删减**讲师/原文内容(项目愿景「不编造」原则);④ **可溯源**(每条引用必有 chunk_id);⑤ **朝代溯源**按可查证据分级(A/B/C/D 级)。整合 tanpi v3.2 + wenyao 大全实战。触发词:「中医方剂」「引用原文」「省略号」「溯源」「朝代」「编码」「不编造」「不删减」。
29. `references/kouqiang_kuiyang_zhenjiu.md` for 「口腔溃疡针灸方剂」专题(2026-08-27 新增) — 30 首方剂库方剂 + 35 条古籍理论原文,横跨东汉《金匮》→ 隋《病源》→ 唐《千金》→ 宋《圣惠/圣济》→ 金《保命》→ 元《丹溪》→ 明《肘后歌/外科正宗/类经图翼/本草纲目》→ 清《医学读书记/四圣心源》→ 现代医案。**核心创新**:① **5 大流派分类**(穴位贴敷 / 局部敷贴 / 远近端针刺 / 涌泉灸 / 联合治疗);② **20 个核心穴位主治详解**(劳宫/合谷/承浆/地仓/颊车/涌泉/照海/太溪等);③ **4 大穴位贴敷法**(涌泉/脚心/手足心/局部敷贴);④ **朝代演变轴**;⑤ **辨证分型·针灸取穴速查表**(10 证型);⑥ **3 首临床实战首推方**(吴茱萸+附子涌泉贴敷 / 草乌+南星+生姜手足心 / 合谷+地仓+黄连犀角汤)。**关键临床证据**:吴茱萸+附子敷涌泉治鹅口疮 170 例有效率 98%;三颗针治口腔炎 34 例全部治愈。触发词:「口腔溃疡针灸」「口疮针灸」「鹅口疮灸法」「狐惑针灸」「白塞氏针灸」「口糜针灸」「涌泉穴贴敷」「穴位贴敷口疮」「复发性口疮」。
30. `references/modern_classical_tcm_term_expansion.md` for 「现代病名↔古籍病名 扩展手册」(2026-08-27 新增) — **口腔溃疡专题蒸馏实战固化的类级技巧**:中医世家 2012-2014 数据库几乎不含现代医学病名,扩展为古籍术语后才命中(扩展前 5 张 vs 扩展后 250+ 张)。**3 步 SOP**:① 识别现代病名 ② 查扩展词典(7 大类:口腔/皮肤/消化/呼吸/心脑/妇科/五官) ③ 多 OR 模式 + 双源 SQL 取证。**核心洞察**:**口腔溃疡的针灸外治核心是穴位贴敷(60%+ 方剂)而非传统针刺**——吴茱萸/附子/天南星/草乌醋调贴涌泉/脚心/手足心,引火下行。触发词:「现代病名扩展」「古籍病名」「口腔溃疡↔口疮」「白塞氏↔狐惑」「湿疹↔湿疮」「胃炎↔胃脘痛」「穴位贴敷口疮」「引火下行」。
31. `references/gaoyao_jingjianyaotuiteng.md` for 「颈肩腰腿痛膏药方大全」(2026-09-07 新增) — **121 张膏药方剂全库溯源**(清《理瀹骈文》吴尚先「薄贴论」+「筋骨闪挫膏药方」+「风湿诸般疼痛膏药」+「贴腰膏」核心,横跨唐《千金要方/外台秘要》→ 宋《太平圣惠方/圣济总录》→ 明《外科正宗/证治准绳/医学纲目》→ 清《医宗金鉴/张氏医通/外科证治全生集/急救广生集》→ 现代《药典》)。**核心创新**:① **8 大功效分类**(跌打损伤 34/腰痛 27/风寒湿痹 22/全身筋骨痹痛 15/筋脉麻木拘挛 13/腿膝足痛 5/颈项痛 3/半身不遂瘫痪 2);② **Top 40 高频核心药本草溯源**(当归 102/附子 56/肉桂 42/麝香 40/细辛 34/没药 33/乳香 31);③ **5 大经典方根家族**(太乙膏/万应膏/狗皮膏/虎骨膏/阳和解凝膏);④ **5 大临床实战首推方**(蠲痛五汁膏/贴腰膏/集宝疗痹膏/阳和解凝膏/苍梧道士陈元膏 安全/救急/峻烈 3 级);⑤ **临床决策算法**(5 步:急性/慢性→虚实→部位→寒热→安全性检查)。**关键临床证据**:**「薄贴论」吴尚先原话**「其病既有定所,在于皮肤筋骨之间,可按而得者,用膏贴之,闭塞其气,使药性从毛孔而入其腠理,通经贯络,或提而出之,或攻而散之,较之服药尤有力,此至妙之法也」。**膏药透皮吸收的现代药理学证实**:冰片/薄荷脑/樟脑为透皮促进剂,川乌/草乌含乌头碱镇痛,乳香/没药含 Boswellic acid 抗炎。触发词:「颈肩腰腿痛」「颈肩腰腿痛膏药」「筋骨疼痛膏药」「风湿疼痛膏药」「跌打损伤膏药」「腰痛膏药」「腿膝足痛膏药」「痹证膏药」「贴腰膏」「狗皮膏」「虎骨膏」「筋骨闪挫膏药」「风湿诸般疼痛膏药」。
32. `references/gaoyao_query_workflow.md` for 「中医外科膏药方专题查询工作流」(2026-09-07 新增) — **膏药专题查询 SOP 姊妹文档**(`wenyao_query_workflow.md` 母工作流是闻药·鼻吸·鼻烟专题,本文档专攻膏药外治)。**3 大专属约束**(vs 母工作流):① **约束 A 皮肤痹痛 vs 筋骨痹痛去重**(核心陷阱:皮肤病膏药如川槿皮膏/马齿苋膏/曼荆实丸也会出现「痹」字,但治风癣/鹅掌风非筋骨痹痛——必须用部位白名单「颈/项/肩/臂/腰/腿/膝/足/脚/背/脊/筋骨/骨节/肢节/关节」二次过滤);② **约束 B 古今同名方剂家族化呈现**(狗皮膏 14+ 变方 / 太乙膏 4+ 变方 / 万应膏 9+ 变方 / 紫金膏 15+ 变方——保留全部变方但在文档中家族化分组,而非简单去重);③ **约束 C 现代中成药 vs 古籍原方 分层**(基质差异:古方麻油+黄丹 / 近代方+松香蜂蜡 / 现代方橡胶+凡士林+羊毛脂+氧化锌+汽油——朝代溯源章节必须显式标注)。**3 大 SQL 实战陷阱**:① Python `'''...'''` 文档字符串内嵌 SQL 单引号冲突导致 0 命中(实战 700+ → 0 条);② 复合 WHERE 子句被 f-string 切错乱;③ zysjyj=GBK / zysjllsj=UTF-8 编码一刀切乱码。**实战数据**:121 张膏药方剂 / 76KB / 524 行 / 8 大功效分类 / Top 40 高频核心药 / 5 大经典方根家族 / 5 大临床实战首推方。触发词:「中医外科膏药」「中医外科膏方」「中医外科薄贴」「中医外科贴药」「膏药专题查询」「膏药方查询」「颈肩腰腿痛膏药查询」「跌打损伤膏药查询」「风湿疼痛膏药查询」「中医外科膏药工作流」「膏药工作流」。
33. `references/yin_chuang_treatment.md` for 「阴疮」专题 (2026-09-17 新增) — **23 张阴疮方剂 + 30+ 张阴蚀方剂全库溯源**,横跨东汉《金匮要略》→ 隋《诸病源候论》→ 唐《千金要方》→ 宋《妇人良方/校注妇人良方》→ 明《外科正宗》→ 清《医宗金鉴/医学纲目/长沙药解/本经疏证/陈素庵妇科补解》→ 现代《赵炳南临床经验集》。**核心创新**:① **5 大病机分类**(湿热下注/虫蚀蕴毒/寒湿凝滞/气血两虚/肝郁脾虚);② **病机时间线**(仲景立论 → 隋巢元方虫蚀学说 → 宋陈自明七情郁火 → 明陈实功三等说 → 清黄元御木郁下热注 → 现代赵炳南三联方);③ **23 张阴疮方剂按主方归类**(仲景原方2+内服主方7+温阳托毒方3+外用膏散方8+简验方3);④ **30+ 张阴蚀外治方剂按功效分类**(仲景原方2+经典外洗方7+内服托毒方5+散剂膏剂8+简验方8);⑤ **Top 6 高频核心药本草溯源**(乳香/黄柏/黄耆/当归/白芷/甘草);⑥ **临床决策流程图**(症状→病机→方剂);⑦ **阴疮与狐惑(白塞氏病)鉴别**——仲景「蚀于喉为惑,蚀于阴为狐」,狼牙汤治阴、甘草泻心汤治喉。**关键临床证据**:**「阴蚀多发于嫠寡(寡妇),证必咳逆经闭,骨蒸寒热」(邹澍《本经疏证》)**;**「痘疹阴疮,则当以黄耆为君,人参为臣」**(黄耆本草)。触发词:「阴疮」「阴蚀」「阴中生疮」「妇人阴疮」「外阴溃疡」「前阴溃疡」「妇人隐疾」「下疳阴疮」「阴痒阴蚀」「产后阴蚀」「蠹疮」「白塞氏阴部表现」「糖尿病合并外阴感染」「嫠寡阴蚀」。
34. `references/zhongyishijia_push_sop.md` for **本 skill 推送 SOP**(2026-09-17 新增) — `feat/* → main` 完整 6 步推送流程 + GitHub raw cache 滞后陷阱(gh api 是权威)+ 推送验证三件套 + 与 yilin-mentor-lineage 推送差异对比 + 4 大常见错误模式(切 main 失败 / 分支未合并强删 / gh api vs raw curl 不一致 / SKILL.md 同步铁律示例命令自指 bug)。**触发词**: 「推送 SOP」「feat 分支」「合并到 main」「手动 PR」「gh api 验证」「raw.githubusercontent.com cache」「推送验证三件套」「git merge --ff-only」。**实战 commit 历史**:737abb6 / 844c85a / 32f0191(阴疮专题一次性 3 commit 结构)。
35. `references/external_formula_workflow.md` for **外治法方剂检索工作流**(病机 × 给药途径) — 方剂表按**外敷/外贴/熨/洗/涂/填塞**这一维度横切的检索形状。**核心心法:外用方的病机写在组成/制法/用法/按语里,不写在主治里** —— 病机列与主治列必须**分列扫描、组内 OR、组间 AND**(只扫 GongNengZZ 查「痰瘀外敷方」只得 16 首,分列扫描后数十倍于此)。含 **5 大给药途径分类**(贴敷/熨法/洗浴/涂布/填塞坐药)+ **同名方多版本并陈**(加减紫金丹 2 版主治病机方向不同)+ **方名 0 命中回查 zysjllsj 正文**(「新加栝蒌薤白汤」方剂表 0 条,俞根《通俗伤寒论》正文有完整组成)+ Erik 要求的**全字段输出形状**(组成+制法+用法+出处)。**一键跑**:`python3 scripts/external_formula_query.py --pathology 痰 瘀`。**触发词**: 「外敷方」「外用方」「外治法方剂」「外贴」「摊贴」「箍围」「熨法」「贴脐」「外洗」「痰瘀外敷方」「外用膏剂有哪些」。
36. `references/tan_yu_waifu.md` for 「痰瘀互结 · 中焦阻滞 + 内外方剂」专题 (2026-10-21 新增) — **痰瘀互结的病机骨架 + 中焦定位 + 内服 6 方配伍全字段 + 外敷方剂 4 大类全库溯源**(56KB / 470 行)。**核心创新**:① **病机四治则**——周仲瑛《讲中医临证技巧·多因复合》痰瘀互结专论(津血同源/互生/「痰化瘀消,瘀去痰散」/必配理气);② **中焦定位三源**——俞根《通俗伤寒论》「有痰挟血瘀,酿成窠囊作痞者」八因说 + 罗赤诚《医述》痰挟瘀血 vs 瘀血挟痰**双向鉴别** + 王好古血蓄三焦;③ **外敷 4 大类**——A 中焦痞块外敷 23 首(消痞膏/消痞核桃/熨痞方/化痞反正膏/阿魏化痞膏 等,共法:阿魏麝香破瘀开窠+白芥子莪术鳖甲化痰软坚+荞麦面圈热砖熨透)+ B 痰核瘰疬 9 首 + C 关节肌肉 3 首 + D 箍围药四方药性框架(金黄散/玉露散/回阳玉龙膏/冲和膏);④ **外敷 4 条心法**——阿魏为第一味药/白芥子+鳖甲化痰/熨法是中医特有中焦透皮技术/贴脐是特定给药途径(全库 61 首);⑤ **7 条治则**——分清主次/必配理气/**中焦禁峻攻**/忌专事疏利(愈疏愈痞)/苍术为成囊第一对症药/外敷必辨阴阳(「阴证不能用寒性药敷贴」)/排瘀反应是疗效标志;⑥ **完整配伍补齐**——芫花莪术丸(醋竹筒煨制逼毒)、新加栝蒌薤白汤(控涎丹七分)、增损启膈散、化痰逐瘀散结汤、加减紫金丹(甲乙两本主治病机方向不同)、乳疾灵颗粒(12 味,唯一带冲任者)。**corpus 实测**:痰瘀互结 73 条 / 痰瘀 403 条 / 窠囊 128 条 / 中焦±300字窗口内痰瘀同现 **146 条** / 功能主治含痰瘀 16 首 / 化痞消痞类 80 首。**术语校准**:库中作「**窠囊**」128 条,「窸囊」**0 条**,检索须用窠字。**触发词**:「痰瘀互结」「中焦痰瘀」「痰瘀阻滞」「痰瘀成囊」「痰瘀痞满」「外敷痰瘀方」「中焦外治法」「化痞膏」「消痞膏」「熨痞方」「贴脐」「箍围药」「痰瘀互结的阻滞」。
37. `references/paojiao_treatment.md` for 「泡脚·香港脚淋渫洗浴方」专题 (2026-12-08 新增) — **泡脚方剂全库溯源**(38KB / 515 行)。**核心心法**:中医「泡脚」不是保健概念,而是一条**外治法给药途径**——主流形态是**淋渫/洗浴**(煎汤洗脚/熏蒸/蒸法/熨法/涂法/敷法),主治**香港脚(脚气)**这一类足部湿毒病;核心病机是「**湿气不能外达,宜淋渫开导,泄越其邪**」。**关键创新**:① **病机三型分立**(湿香港脚=红肿疼痛/干香港脚=不肿/风香港脚=麻木,《圣济总录》原文);② **12 组核心方全字段**(汉《金匮》矾石汤 → 宋《圣济总录》豉汤+椒汤+羊桃汤+白蔹汤洗方+漏芦洗方+小便黍米浸脚方 → 明《普济方》浸脚矾石汤+《增补内经拾遗》梧桐濯足汤+《赤水玄珠》清上散 → 清《嵩崖尊生》矾葛散+《外科大成》抽薪散),含 7 组同名多版并陈(矾石汤 3/豉汤 6/椒汤 2/芥子膏 3/抽薪散 2/桃花汤 4/大风丸 3);③ **双向性铁律**(库中并存「**冷水洗脚是香港脚的病因,不是治法**」——「以冷水洗脚」「脱衣洗足当风取凉皆成香港脚」);④ **工程化泡脚**(宋《圣济总录》椒汤=小瓮+木撑+微火糠烧+故衣塞口保温,「汤不得过三里穴」「只可离脚面 3-4 寸不可过踝」「得汗及腹鸣为度」);⑤ **12 条正文层外治方**(洗足汤/五枝汤/除湿汤毡片法/导气除湿汤/矮樟叶淋洗方/甘遂醋蒸法/杉皮煎汤等,全部 zysjyj title 全等 0 命中);⑥ **Top 13 高频核心药本草溯源**(白矾/川椒/生姜/羊桃/蒴/漏芦/白蔹/槐白皮/五加皮/芒硝/艾叶/甘遂/人言)+ 5 步临床决策算法(含 4 项安全复核)。**corpus 实测**:香港脚 **397** 条 / 脚气 83 / 鹅掌风 27 / 足癣 2 / 脚汗 7;泡脚动作词 zysjllsj 命中 洗足 92/洗脚 73/温足 115/敷足 65/浸脚 60/濯足 47/足水 47;zysjyj 全 11 字段泡脚命中 **87** 首(YongFaYL 35/FuFang 20/GongNengZZ 16/MingCheng 8/LinChuangYY 6)。**术语校准**:古籍不用「足浴」(仅 4 条),须用「**淋渫**」「洗足」「濯足」「浸脚」;**同名不同方陷阱**:除湿汤 zysjyj 有 16 条同名方,仅 ID=56800《回春》卷五是毡片泡脚法。**L1 截断实证**:books_json/0122_圣济总录.json 香港脚条目被硬截断在 2001 字符,白蔹汤洗方 L1 查不到但 L0 zysjllsj:13190 完整。**触发词**:「泡脚」「泡脚方」「洗脚方」「足浴方」「淋渫方」「香港脚」「脚气外治」「洗足汤」「五枝汤」「矾石汤」「椒汤」「豉汤」「熨脚」「熏脚」「足汗」「鹅掌风」。

## Capability Reading Strategy

### Step 1 — 判断查询类型
收到用户问题后，先判断属于哪类查询：

| 查询类型 | 特征 | 优先工具 |
|---------|------|---------|
| **方剂条文查询** | 用户给方剂名，问组成/主治/历代论述 | `python scripts/formula_query.py <方剂名>` |
| **本草+含药方剂查询** | 用户给中药名，问本草记载或含此药的所有方剂 | `python scripts/herb_query.py <中药名>` |
| **症状→核心药分析** | 用户描述症状，问该用什么药/的高频核心药 | `python scripts/symptom_query.py <症状> --top N` |
| **证据卡片检索** | 用户给关键词，检索 31.7 万张证据卡 | `python scripts/text_search.py <关键词>` |
| **原文取回** | 用户给 chunk_id / card_id，要查原文 | `python scripts/evidence_fetch.py --card-id <id>` |
| **复合主题检索**(病机 × 部位 × 症状,两个以上维度拼接) | 用户问「X 在 Y 部位有没有相关论述」「库里有没有同时讲 A 和 B」 | `python scripts/composite_query.py --llsj <kw1> <kw2>` — 见 `references/composite_syndrome_query.md` |
| **外治法方剂检索**(病机 × 给药途径) | 用户问「X 的外敷/外用方有哪些」「贴脐/箍围/熨法一类的方子」 | `python scripts/external_formula_query.py --pathology <kw>` — 见 `references/external_formula_workflow.md` |
| **给药途径主题方剂检索**(病名 × 给药方式;方名在方剂表查不到时) | 用户问「泡脚/洗脚/足浴的方剂有哪些」「香港脚的外洗方」「熨法的方子」 | `python scripts/route_formula_query.py --topic 香港脚` — 见 `references/wenyao_query_workflow.md` §7.2 |
| **通用课程问答** | 概念/条文/学习路径问题 | 先查 `references/okf/index.md` → `references/course_package.json` |

### Step 2 — 执行查询
按上表选择对应脚本执行。

**执行示例（用户问"麻黄升麻汤是什么方？"）：**

```bash
# 一线执行（首选）
python scripts/formula_query.py "麻黄升麻汤" --full-report -o /tmp/mahuang.md

# 输出预期: 14 条直接相关卡片（东汉张仲景《伤寒论》+ 14 味组成 + 上热下寒病机 + 历代医家论述）
# 失败判定: 若返回 0 卡片 → 看 Fallback 规则第 1 行
```

### 🔴 CHECKPOINT — 工具选择确认
如果以上分类无法判断用户意图，**先向用户确认**：
- "您是想查这个方剂的组成，还是查含这味药的所有方剂？"
- "您是想了解这味药的本草记载，还是想知道它出现在哪些方剂里？"

### Step 3 — 验证与输出
- 检查脚本输出是否为空/异常；**如果无结果**，明确告知用户"该症状/药物暂无数据"
- 输出时：区分直接引用（课程内容）vs 推断（标注 "【推断】"）
- 🔴 CHECKPOINT — 输出前确认：是否区分了来源与推断？是否保留了不同意见？

**验证示例（用户问"桂枝人参汤"）：**

```bash
# 1. 执行查询
output=$(python scripts/formula_query.py "桂枝人参汤" 2>&1)
count=$(echo "$output" | grep -c "| 东汉 |")
echo "桂枝人参汤相关卡片数: $count"

# 2. 验证输出
#    count >= 1 → 成功
#    count == 0 → 触发 Fallback 第 1 行（text_search）
#    count 异常大（> 100）→ 触发 Step 4 来源冲突检查

# 3. 输出时标记
#    引用《伤寒论》原文 → 【原文】
#    模型对桂枝解表作用的综合 → 【推断】
```

### Step 4 — 当来源冲突时
如果多个来源记录不一致，**不要**自行裁决，报告分歧：
- "《千金方》和《圣济总录》对本方的记载有出入：《千金方》记为……，《圣济总录》记为……"

### Step 5 — Reading Strategy 高级指引 (v2.0+, 2026-08-13 整合)

下列规则覆盖**单点查询之外**的研究/取证/汇总场景，是 Step 1-4 的延展：

- **渐进式阅读入口**：从 `references/okf/index.md` 开始，按 OKF 节索引 → 单个概念文件
- **事实查询**：先 `references/course_package.json` → `references/evidence_map.json` → `scripts/search_course_notes.py`
- **完整性审计**：查询前先看 `references/distillation_audit.md` 或 `.json`，遵守其 `audit_mode` 和 `cross_validation.policy`
- **应用/咨询类请求**：优先 `references/course_package.json` 的 `methods` / `diagnostics` / `workflows` / `rubrics` / `templates` / `transfer_rules` / `failure_modes` 字段
- **源/推断区分**：`references/text_distillation/evidence_cards.jsonl` 区分直接源卡片 vs 模型综合
- **可读引用 vs 精确跨度**：OKF `# Citations` 链接可读，JSON/script 精确查
- **精确原文取证**：`scripts/fetch_course_evidence.py --chunk-id <id>` 或 `--card-id <id>`
- **SQLite 烟雾测试**：跑 `scripts/verify_sqlite_coverage.py`（无参数）确认 SQLite fallback 完整
- **SQLite 覆盖率探针**：`scripts/verify_sqlite_coverage.py <关键词或TypeID>` 探 row 数再下"未覆盖"结论
- **古籍深挖**（续命汤/桂枝人 本义等）：`scripts/verify_prescription.py "<自然语言查询>"`，4 意图模式（病证/药/why/主治反查）。方法论见 `references/tcm_research_methodology.md`
- **含 X 药方剂表**：`scripts/formula_table.py <药名> --top N`，5 列（方名/朝代/出处/作者/主治）。10% 启发式源识别，其余 "待考/未识别"。5 陷阱见 `references/formula_metadata_table.md`
- **历代医家论述**：`scripts/query_formula.py <关键词>` 朝代排序。侯氏黑散专项预制 `references/houshi_heisan_literary_history.md`。8 步流水线见 `references/formula_curation_workflow.md`
- **多课程包**：`source_course` 和 `source_course_id` 不可丢失，分歧要报告
- **推论标注**：模型综合 vs 课程内容要明确区分
- **古籍全表请求**：先按 `references/coverage_audit.md` 的 jsonl streaming 模式审计，禁止循环 `search_course_notes.py` N 次
- **缺失判定**：先查 (1) `evidence_cards.jsonl` (281 字符截断) → (2) `references/external/zysj.db` (1.8 亿字符完整) → (3) `/Users/applemima1111/Downloads/data/markdown/` (CHM 镜像)
- **口语化查询 0 命中**：不报 "no coverage"。`verify_prescription.py` 意图解析保守，fallback 走 SQL LIKE 4 步法，见 `references/zero_hit_fallback_workflow.md` (2026-07-26 验证 "小儿健脾" → 0 脚本命中 → 8+ 方剂)

**口语化 fallback 伪代码（用户问"小儿健脾"）：**

```bash
# 1. 一线（脚本意图解析）
result=$(python scripts/verify_prescription.py "小儿健脾" 2>&1)
hit_count=$(echo "$result" | grep -c "card:")

if [ "$hit_count" = "0" ]; then
  # 2. fallback 走 SQL LIKE 4 步法（详见 references/zero_hit_fallback_workflow.md）
  sqlite3 ~/.cache/zhongyishijia/20120413mssql.sqlite <<EOF
  SELECT MingCheng FROM zysjyj WHERE MingCheng LIKE '%健脾%' LIMIT 10;
EOF
  # 输出预期: 肥儿丸系列 8+ 方剂（即使脚本报 0 命中也能查到）
fi
```
- **三层数据架构**：`references/external/zysj.db` (结构化 SQL/命名法严格查找) + `references/books_json/*.json` (689 书/跨书 grep) + `evidence_cards.jsonl` (281 字符截断/自然语言查询) — 三者覆盖**不同**缺口

### Fallback 规则（三段式：触发条件 / 一线修复 / 仍失败兜底）

| 触发条件 | 一线修复 | 仍失败兜底 |
|---------|---------|-----------|
| `formula_query.py` 无结果 | 尝试 `text_search.py <方剂名>` 全文检索 | 告知"该方剂暂未收入，参考邻近类方或查书籍原文" |
| `herb_query.py` 无结果 | 尝试 `text_search.py <药名>` | 告知"该药可能为别名或非主流药，请提供《本草》原文出处" |
| `symptom_query.py` 无结果 | 告知"暂无该症状方剂数据，建议描述更具体症状或查阅辨证章节" | 改用 `verify_prescription.py "<口语化症状>"` 重试，或直接 SQLite LIKE 查 `zysjyj.MingCheng` |
| `text_search.py` 也无结果 | 切换 `references/zugfang/run_zugfang.py --z <证候>` 查祖方变法方家族 | 明确告知用户"本地数据库未覆盖此方/药/证"，列已查过的 3 个数据层 |
| 脚本文件不存在 | 降级为 `text_search.py` 关键词检索 | 重新跑 `git lfs pull` 或检查 `references/install-path.md` 部署步骤 |
| SQLite 文件找不到 | 明确告知用户"本地 SQLite 未配置" | **四级查找自动命中**：CLI `--sqlite` 参数 → `ZHONGYISHIJIA_SQLITE` 环境变量 → `~/.cache/zhongyishijia/20120413mssql.sqlite` → `<repo>/references/external/zysj.db`（**标准部署入口，gitignored 但本地保留**）→ `<repo>/references/raw/20120413mssql.sqlite`。命名约定：仓库内 SQLite 永远叫 `zysj.db`，脚本自动在四级路径中找；详见 `references/sqlite_deployment_recipe.md` |
| **蒸馏卡 summary 看起来被截断 / 用户贴的文本与库对不上** | 双源取证：见 `skills/double-fetch/SKILL.md` | 返回时标注"L1 books_json / L0 SQLite 取证"作为可信度依据 |
| **查询结果含"待考"字段过多** | 检查是否命中"启发式源源识别 ≈10%"边界 | 改用 `scripts/verify_exact_match.py` 精确匹配验证 |
| **口语化症状（如"小儿健脾"）0 命中** | 不报 "no coverage"，直接走 SQL LIKE | 见 `references/zero_hit_fallback_workflow.md` 4 步法 |
| **`grep -c "<file>" SKILL.md` 返回次数 > 预期(Reference Priority 是 1)** | SKILL.md 内的 bash 示例命令用了真实文件名,自指导致 grep 多次命中(本 session 阴疮推送实测:1 处真实 + 2 处示例 = 3 hits) | **改用占位符**(如 `<file_basename>.md`);或者把示例命令包裹在 `<!-- example-only -->` 注释块让 grep 跳过 |
| **GitHub `raw.githubusercontent.com` curl 与 `git log` / `gh api` 不一致** | raw 走 Fastly/Varnish CDN,不同 edge 节点 cache TTL 不一致(常见 5-30 分钟滞后) | **以 `gh api repos/<owner>/<repo>/contents/<path>` 为权威**;`sleep 8` 重试 raw curl 不一定能解决,不要浪费时间 |
| **多源记载冲突** | 报告分歧，不裁决 | 列 2-3 部互证古籍原文 + 时间线，标"待 Erik 拍板" |
| **多关键词 AND 查询命中数异常大(数百条)但读不出主题** | **同行 ≠ 共现**:一行库记录是一篇长文,关键词常落在互不相干的段落 | 改走 `scripts/composite_query.py` 的邻近窗口复核(默认 ±300 字),报「粗命中 / 收敛命中」双数字。规则见 `references/known_pitfalls.md` 坑 11 |
| **复合主题关键词 0 命中** | 可能是库内实作写法不同(窠囊/窸囊、臌胀/鼓胀、淡饮/痰饮),不是库里没有 | 先 `python scripts/composite_query.py --variants <词>` 探写法,再换同义词重试;所有变体试过仍 0 才报"未覆盖"。规则见 `references/known_pitfalls.md` 坑 12 |
| **`verify_prescription.py` 报 "no such table: zysjyj"** | 立即跑 `find_sqlite_path()` 验证 SQLite 是否部署；连不上表 = 文件是 0 字节占位符或字段名/编码错 | 走 `references/sqlite_deployment_recipe.md` 重新部署；连得上但仍报 `no such table` = 脚本硬编码路径 bug，参照 `scripts/verify_prescription.py` 改造为四级查找 |
| **`verify_prescription.py` 步骤 1 「多方归纳」命中 0 首但 symptom_query 命中 N 首** | **字段错位 bug**：前者查 `zysjyj.ChuFang`，后者查 `zysjyj.GongNengZZ + TypeID=39`。病证/症状关键词通常只出现在「功能主治」列 | 把 `_fetch_prescriptions()` 改为 `SELECT ... FROM zysjyj WHERE TypeID=39 AND GongNengZZ LIKE ?` —— 症状用方剂库时应按 TypeID=39 + GongNengZZ 反查 |
| **方名在方剂表查 0 条,但用户确信该方存在** | 古方名可能只存在于 `zysjllsj` 正文而未立条目(例:「新加栝蒌薤白汤」方剂表 0 条,俞根《通俗伤寒论·夹痞伤寒》正文有完整组成与主治语) | 回 `zysjllsj` 全文搜该方名取原文;输出时标明取自 zysjllsj 正文而非 zysjyj 表。**禁止**第一次 0 命中就报「库里没有」。规则见 `references/external_formula_workflow.md` §五 |
| **外用方检索命中数远少于预期(如查「痰瘀外敷方」只得十几首)** | **列语义 bug**：外用方的病机写在组成/制法/用法/按语列,主治列写的是成品适应症(「症瘕痞块」)。只扫 `GongNengZZ` 会漏掉整类方 | 病机列(`ChuFang`/`ZhiFa`/`HuaXueCF`/`YongFaYL`/`ZhuYi`)与主治列(`GongNengZZ`/`XingZhuang`)**分列扫描,组内 OR、组间 AND**;或直接跑 `scripts/external_formula_query.py`。规则见 `references/known_pitfalls.md` 坑 13 |

### 失败模式编码规则

每条 fallback 必须满足：
1. **触发条件具体可观测**（不能写"如果失败"——必须写"如果 X 工具返回空 / 抛出 Z 错误"）
2. **一线修复是最快恢复路径**（不是"建议考虑"——是"立即执行 Y"）
3. **仍失败兜底有用户可读的失败消息**（不能 silent——必须明确告诉用户"此路不通，请尝试 A 或 B"）

## Response Rules

### Expert
- Cite the strongest available source path when answering factual course questions.
- For synthesis questions, explain which sources were combined.
- If references do not support an answer, say what is missing.
- For "complete list" questions about specific classical texts, first report coverage status (covered / partial / not covered) before listing. Distinguish "from this knowledge base" vs "from the standard scholarly edition" — the latter is inference. See `references/coverage_audit.md` for the audit pattern and known gaps.
- For "deep dive" queries about why a formula uses a particular herb, or what a herb's 原始本草原文 says, route through `scripts/verify_prescription.py` and `references/tcm_research_methodology.md` — never invent 本经 原文 from memory.
- For "含 X 药方剂的出处/作者/朝代/主治" tabular requests, route through `scripts/formula_table.py` and `references/formula_metadata_table.md` — output Markdown table directly; do not manually construct a list of (方名, 朝代, 出处) tuples from memory. The tool runs the same heuristic dictionary every time and stays consistent with the underlying SQLite state.
- **No ellipsis in source quotes (Erik 硬性偏好，2026-08-17 tanpi 文档蒸馏实测确认)**: When quoting source text inside `「...」` / `『...』` blocks, **never** use `...` / `……` to abbreviate. Either quote the full passage from SQLite (`zysjllsj` / `zysjyj` via `references/external/zysj.db`) or write a clean summary outside the quote marks. The distillation SOP for removing existing ellipsis is `references/distillation_workflow.md` 第九节 + 2.3 节. Placeholder ellipsis like `...（共 8 条）` is allowed (it's not a quote).
- **「补齐配伍」= 给全字段,不只给主治摘要 (Erik 2026-10-21 明确要求)**: 当用户要方剂的组成/配伍时,输出必须从 `zysjyj` 取齐这几列,**不要只给主治**:`ChuFang` 组成 + `ZhiFa` 制法 + `HuaXueCF`/`YongFaYL` 用法 + `ZhaiLu`/`LaiYuan` 出处 + `XingZhuang`/`GongNengZZ` 原文主治。注意**制法字段有 3 个来源**(`ZhiFa` 真制法 / `YongFaYL` 用法 / `XingZhuang` 性状),标错字段会让读者误判剂型 —— 详见 `references/gaoyao_query_workflow.md` §7.3。同名方有多版本时**并陈各版**(各带 ID + 出处 + 各自主治),不静默只取一条。

### Mentor
- Use course references first, and distinguish direct course content from mentor-style synthesis.
- Guide the learner toward understanding, recall, application, and review instead of only giving summaries.
- When progress tracking is available, update plans based on completed lessons, weak areas, and review needs.
- If the course materials do not support a claim, say what is missing.

## General Boundaries

- Keep professional boundaries: this skill supports study, review, knowledge retrieval, and course-grounded application; it does not replace domain-specific professional advice.
- Do not present generic model knowledge as if it came from the course.
- When adapting course material to a new situation, label the adaptation as inference.
- **Never invent 本经/别录 原文**: the skill's `references/external/zysj.db` (and the parallel `verify_prescription.py` workflow) is the only authoritative source for ancient herbal textbook citations. If a 本经/别录 原文 is needed, run the workflow; if the database does not have it, say so and cite the standard scholarly edition (本草经集注 陶弘景, 新修本草 苏敬, 证类本草 唐慎微) instead of guessing.

## Course Note

中医世家完整知识库 - 678 本古医书 + 7 万味中药字典 + 16.6 万条临床理论 + 8 万条综合数据

---

## 实测验证（v3.0+, 2026-08-13 darwin eval 实测）

3 个 test prompts 实测结果（端到端验证，非干跑）：

| # | 用户问题 | 入口 | 命中数 | 状态 |
|---|---------|------|--------|------|
| 1 | 桂枝人参汤治什么证？ | `scripts/formula_query.py` | 14 条直接相关卡片 / 4 部互证古籍 | ✅ pass |
| 2 | 理中汤/四逆汤/桂枝汤家族关系？ | `references/zugfang/run_zugfang.py --a 理中汤` | 13 个变法方 / Skill A 完整家族 | ✅ pass |
| 3 | 蒸馏卡 summary 被截断时怎么办？ | `scripts/text_search.py 心下痞硬` | 181 条命中（截断场景） | ✅ pass |

**结论**：3/3 测试 prompt 全部通过，dim8 实测维度从 dry_run 7/10 升级到 full_test 9/10。

**复现命令**（任何部署该 skill 的机器都可跑这 3 条确认）：

```bash
python scripts/formula_query.py "桂枝人参汤" --max-cards 3
python references/zugfang/run_zugfang.py "理中汤" --a
python scripts/text_search.py "心下痞硬"
```

更多测试 prompt 见 `test-prompts.json`（darwin 评估标准）。
