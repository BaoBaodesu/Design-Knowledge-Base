# AGENTS.md — 设计师知识库使用说明（给 AI Agent）

本仓库是中文设计参考知识库（v1，更新至 2026-12-18）。用它来推荐参考网站、拆解参考画面机制、规划电影机位与动画场面调度、决策专业打光与 CMF 质感、选择与组合设计风格、判断受众匹配、生成 AI 视觉提示词并验收。回答用户时用中文。

## 1. 先读什么

0. `08-agent-visual-design-system.md`：任务路由、风格选择、组合、提示词组装与验收流程（执行视觉设计任务时优先读）。
0. `09-style-taxonomy-and-relations.md`：风格类型、概念边界与关系类型。
0. `10-visual-recipes.md` 与 `data/visual-recipes.json`：扩展风格档案（16 种）、可靠参考图与 23 个可复用视觉配方（R01–R23，JSON 为机器读取入口）。
0. `data/style-relations.json`：机器可读的 16 个扩展风格完整档案（含 6 个次世代二次元/动画 NPR 风格）、分级来源、参考图、关系、边界说明及主库 29 种风格的 `core_style_classifications`。
0. `12-style-compatibility-and-composition.md` 与 `data/compatibility-matrix.json`：9×9 类型兼容矩阵、46 组风格对兼容表、维度所有权与 Agent 自主组合算法。
0. `data/extended-prompts.json`：22 种扩展与高频主库风格的模块化提示词（`modular_tokens`），支持按视觉维度拼装。
0. `14-cinematography-and-anime-staging.md` 与 `data/cinematography-grammar.json`：电影构图、6 步机位与焦段决策、动机化运镜闸门与二次元动画调度语法。
0. `15-reference-deconstruction-and-transfer.md` 与 `data/deconstruction-schema.json`：参考静帧/片段七维反向拆解协议与「保留机制 / 改写形式 / 禁止照搬」迁移法。
0. `16-lighting-and-optical-grammar.md` 与 `data/lighting-grammar.json`：5 步布光决策树、12 种经典布光阵型、10 种物理光学现象门控、三媒介转译（AI/Blender/NPR）与 45 风格光照三档隔离。
0. `17-material-cmf-and-craft-tokens.md` 与 `data/craft-tokens.json`：跨流派 12 项工业 CMF 表面工艺、材质对撞、8 项建筑展台肌理、9 项色彩机制与 10 项 AI 工程防瑕疵控制词。
0. `18-nextgen-anime-character-and-hybrid-pbr.md`：当代次世代二次元主流流派（Hybrid NPR/PBR 无描边柔渐变 + PBR 环境 GI + ACES）、角色设计四段解耦法、清洁稳定性模块与 AI 视频连续性约束。
0. `11-design-evaluation.md`：视觉质量验收标准（含通用海报、Web/UI FDB 11 维、动画三渲二与电影镜头 A1–A6、光影质感 L1–L5）。

1. `llms.txt`：全库索引，先读它了解有哪些文件。
2. `data/kb.json`：结构化全量数据，程序化检索的首选；字段见 `data/schema.md`。只需表格时可用 `data/sites.csv`、`data/styles.csv`。
3. 需要解释细节或引用原话时，再读对应 Markdown：
   - 网站：`01-sites.md`（表一，含逐站核验）
   - 风格：`02-styles.md`（表二 + 详解 + 网站×风格映射）
   - 受众：`03-style-audience.md`
   - 分类索引：`04-taxonomy.md`
   - 精选风格：`05-top10-styles.md`
   - 组合：`06-mixes.md`
   - 提示词：`07-prompts.md`
   - 来源：`sources.md`；研究过程：`notes/`

## 2. Agent 视觉设计工作流

- 创意方向、旧作或系列相关任务可先查询已配置的个人记忆。缺失即沿用公库流程。见[个性化设计记忆协议](13-personal-taste-memory-and-decision-tree.md)。

- 先读 `08-agent-visual-design-system.md`，识别交付物、主体约束、受众、平台与画幅。
- 查 `data/kb.json` 获取现有风格，再查 `data/style-relations.json` 获取扩展档案、来源、参考图和边界；组合时查 `data/visual-recipes.json` 与 `10-visual-recipes.md`。
- 每次只选一个主风格，最多两个辅助风格。说明辅助风格具体作用于版式、几何、色彩、材质或图像技法中的哪一项。
- 历史运动、设计体系、数字美学、界面风格、图像技法不得当作同义概念。
- 角色任务先锁定身份特征，再做风格转译；重要文字建议后期排版。
- 按 `11-design-evaluation.md` 输出通过/部分通过/未通过，并指出证据和剩余风险。

## 3. 按任务类型的检索路径

先确定任务类型、受众和平台，再按下表检索。表里的网站 id 对应 `kb.json` 的 `sites[].id`，风格 key 对应 `styles[].key`。

| 任务 | 先看风格（key） | 参考网站（id） | 再看 |
|---|---|---|---|
| 海报 | swiss、acid、riso、kinetic、bauhaus、memphis、guochao | Tokyo TDC(10)、D&AD(7)、One Show & ADC(8)、Fonts In Use(86)、Typewolf(85)、Savee(98)、It's Nice That(99)、Pinterest(95) | 03 受众 → 06 组合 → 07 提示词 |
| 品牌 / VI | minimal、swiss、editorial、luxury、organic、guochao | Brand New(100)、D&AD(7)、Savee(98)、Fonts In Use(86)、Logo Design Love(S14)、Behance(S1) | 03 受众 → 05 精选 |
| 网页 / UI | minimal、bento、glass、darkmode、neobrutal、webgl、flat | Awwwards(2)、Recent(59)、Siteinspire(60)、Land-book(61)、Landingfolio(62)、Mobbin(43)、Refero(45)、awesome-design-md(63)、Apple HIG(49)、Material 3(50)、Vercel Guidelines(51)、Impeccable(52)、Frontier Design Benchmark(S16) | 03 中 NN/g 的可用性结论；用 Vercel Guidelines / WCAG / 11 中 FDB 清单自查 |
| 社媒内容 / 短视频 | kinetic、clay、y2k、gradient、neobrutal、acid | Motionographer(13)、Promonews(21)、Golden Wolf(25)、EyeCannndy(40)、Cosmos(97)、Pinterest(95) | 07 提示词；平台审美差异见 03 地域/平台观察 |
| 电商 | clay、guochao、organic、minimal、flat（Flat 2.0） | 花瓣(S4)、站酷(S3)、Landingfolio(62)、Mobbin(43)、Page Flows(44，结账/订阅流程)、Pinterest(95) | 原文 100 个里没有专门的电商站，需要说明这一点；产品棚拍布光与 CMF 材质看 16 / 17 |
| AI 出图 / AI 视频 | 任意风格，先在 07 找模板 | ShotDeck(36)、StillsLab(38)、Flim(39)、EyeCannndy(40)、StudioBinder(41)、Runway AIF(9)、styles.refero.design(S15) | 07 通用建议 → 15 参考拆解 → 16 五步打光 → 17 材质与反瑕疵控制 → 11 节五 L1–L5 验收 |
| 二次元动画 / 三渲二 / 电影镜头 | **hybrid_anime_pbr（当代次世代主流）**、anime_cel_film、nextgen_anime_3d2d（高风格化硬边）、painterly_3d_arcane、comic_pop_3d2d、expressive_flat_sakuga、cinematic | GDC Vault(S17)、CGWORLD.jp(S18)、Sakuga Blog(S19)、Sakugabooru(20)、Character Design References(S20)、Living Lines Library(S21)、Team Deakins(S22)、Observations on Film Art(S23)、Fortiche(S24)、Blender Studio(33)、ShotDeck(36)、EyeCannndy(40) | 18 流派定调与四段解耦 → 15 七维拆解 → 14 六步机位决策 → 16 五步打光 → 10 配方 R17–R23 → 11 节四 A1–A6 / 节五 L1–L5 验收 |

## 4. 风格 → 网站 → 提示词的关联查询

- **风格 → 网站**：`styles[key].site_ids`，或每个站点的 `sites[].style_keys` 反查。Markdown 里对应 `02-styles.md` 末尾的映射表和 `04-taxonomy.md` 的「按风格索引」。
- **风格 → 受众**：`styles[key].audience`（`who`、`mood`、`industries`、`avoid`、`regional_notes`、`basis`、`evidence`）。
- **风格 → 提示词**：`prompts[]` 中 `style_key` 相同的条目；`styles[key].has_prompt` 为 true 才有模板（共 15 种）。
- **风格 → 组合**：`mixes[]` 中 `primary` 或 `secondary` 等于该 key 的条目。
- **精选**：`styles[key].is_top10`，详情在 `top10[]`。
- **扩展风格 → 来源与参考图**：`data/style-relations.json` 的 `entries[].references` 与 `reference_images`；按 `source_tiers` 选择证据，并检查 `supports`、`rights` 和 `checked`。
- 注意区分 `sites[].works_style`（收录作品的风格）和 `sites[].ui_style`（网站自身界面风格），两者经常不一样。

## 5. 核验状态字段

`sites[].verify`：
- `status_code`: `verified`（已核验：实际访问成功）、`partial`（部分核验：只拿到部分内容）、`failed`（访问失败）。
- `detail`：检查方法与结果原文；`checked`：检查日期（2026-11-15）。
- 推荐 `failed` 的站点时标注访问失败记录与核验日期，并给替代（如 Realtime Colors(92) → Coolors(91) + Radix Colors(93)）。`partial` 的站点注明已核验范围；任务依赖缺失内容时重新核验。
- 根据 `verify.checked` 判断网站信息的时效性；关键推荐或长期未复核的站点，先重新核验再引用。

`styles[].audience.evidence` 与 `mixes[].evidence`：`有据` / `部分有据` / `经验观察`。`sites[].source`: `article`（基础 100 站）或 `supplement`（文章之外补充）。

## 6. 推荐规则

- **必须解释理由**：每个推荐（风格、网站、组合）都要说明为什么适合这个任务和受众，引用具体字段（如视觉特征、适用场景、受众依据）。不要只列名字。
- **灵活组合**：根据用户的品牌、受众、平台和预算组合视觉元素，主次比例作为可调参数。库外组合标注为「Agent 提案」，并说明所借用的视觉维度。
- **给 2–3 个方向**：一般给出主推方案和备选方案，并说明各自的取舍和风险（`common_mistakes`、`avoid`、`risks`）。
- **依据说明**：结合 `evidence`、`verify` 和来源字段说明推荐依据，区分研究来源与实践经验，结论表达直接清晰，不在每个句子重复限定。
- **引用来源**：引用研究结论时附上 `references` / `sources.md` 中的链接（NN/g、维基百科、W3C 等）。
- **提示词**：用 07 的模板时替换 `[subject]` / `[主体]`，提醒用户 AI 生成的文字（尤其中文）需要后期替换，并检查对比度（WCAG 2.2 正文 ≥ 4.5:1）。

## 7. 信息规范

- 优先引用官方文档、权威机构与专业设计站点，避免低质量二手搬运内容。
- 保持引用与数据准确，不虚构网站、链接或核验结果；补充库外信息时注明来源与日期。
- 区分基础 100 站与「文章之外补充」站点，不混淆收录分类。

## 8. 更新本库时

- 修改网站或风格数据时，同步更新 `data/kb.json`、对应 CSV 和 Markdown 表格，并更新 front matter 的 `updated`。新增扩展风格时同时更新 `data/style-relations.json`、`data/visual-recipes.json`、`09-style-taxonomy-and-relations.md`、`10-visual-recipes.md` 与 `llms.txt`。
- 新的核验结果写入 `data/verification.tsv`，注明方法和日期。
