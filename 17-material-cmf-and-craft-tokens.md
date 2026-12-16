---
title: "CMF 材质、色彩影调与 AI 工程控制词典"
description: "跨流派可拼装质感修饰层：12 项工业 CMF 表面工艺、材质对撞公式、8 项建筑展台肌理、9 项色彩科学机制与 10 项 AI 视觉生成反瑕疵工程控制指令"
updated: 2026-12-16
tags: [cmf, materials, color-science, ai-control, craft-tokens, prompts, blender]
---

# 17 CMF 材质、色彩影调与 AI 工程控制词典

> 机器可读入口：`data/craft-tokens.json`；打光语法配套：`16-lighting-and-optical-grammar.md`；模块化提示词基础库：`data/extended-prompts.json`；质量验收：`11-design-evaluation.md`。
> 核心参考来源（均已核验）：Physically Based Database（EXT-CRAFT-PHYSICALLYBASED）、Blender Manual — Principled BSDF（EXT-CRAFT-BLENDER-BSDF）、Apple HIG（#49）、Material Design 3（#50）。

## 使用定位与拼装纪律

本词典是独立于具体艺术流派之外的**质感与工程修饰层（Modifier Layer）**，用于将“高级感、冷冽、温润、通透、去塑料感”等抽象形容词转译为模型与 3D 引擎可直接执行的物理表面工艺、色彩机制与反瑕疵约束：

1. **先锁定主风格，再按槽位抽取**：从主风格锁定版式与构图后，再从本词典向 `material_tokens`、`palette_tokens` 与 `negative` 按需注入词条。
2. **材质克制上限**：单个主体优先使用 **2 种形成反差对撞的材质**（如冷硬哑光金属 × 温润微磨砂），整张画面不超过 3 种主材质，防止画面杂乱失焦。
3. **风格边界隔离**：工业 CMF 金属与 3D 表面工艺默认禁用在纯平面印刷/无影风格中（如 `riso`、`de_stijl`、`handdrawn`、`expressive_flat_sakuga`）。

## 1. 工业设计与 CMF 表面工艺（12 项）

### 1.1 金属与硬质精密表面（6 项）

| 材质工艺（中/英） | 物理机制与触感特征 | AI 生图核心 Token（EN） | 3D / Blender Principled BSDF 参考 | 负向避坑词（EN） |
|---|---|---|---|---|
| **阳极氧化铝**<br>Bead-Blasted Anodized Aluminum | 微米级喷砂氧化膜产生细腻均匀漫反射，冷冽哑光、高光柔和而不刺眼（苹果级金属质感） | `bead-blasted anodized aluminum finish, refined cool satin metallic sheen` | `Metallic=0.95`, `Roughness=0.28–0.36`, 叠加极细微高频噪点凹凸 | `glossy cheap chrome, plastic metallic paint` |
| **拉丝各向异性**<br>Anisotropic Brushed Metal | 沿单一加工方向排列的微细丝纹，高光随光源角度定向拉伸流动 | `anisotropic brushed titanium/steel, fine directional linear metal grain` | `Metallic=1.0`, `Anisotropic=0.7–0.9`, `Roughness=0.25–0.35` 配方向性细纹 | `uniform mirror blur, painted flat gray` |
| **CNC 倒角高光**<br>CNC Chamfered Edge Catchlight | 精密铣削的 45° 微小亮面切边，在哑光机身边缘捕捉到一条极锋利精准的反光亮线 | `precision CNC machined chamfered edges catching crisp thin specular highlight` | 几何加 0.3–1mm 真实 Bevel，倒角面 `Roughness=0.08–0.15` 显著低于主平面 | `soft melted rounded CGI edges, sharp razor 90-degree wireframe edge` |
| **喷砂微哑**<br>Micro-Sandblasted Satin Matte | 极细微粒均匀哑光面，几乎无尖锐镜面反射，触感柔和且高级克制 | `micro-sandblasted satin matte finish, ultra-fine non-glare granular texture` | `Roughness=0.45–0.58`, 极细微 Procedural Noise 驱动微小法线起伏 | `glossy shiny plastic, greasy reflection` |
| **PVD 真空镀膜**<br>PVD Mirror Metallic Coating | 高硬度超镜面金属沉积涂层（钛黑/香槟金/冷银），倒影锐利如水银且具深邃金属底色 | `PVD vacuum-deposited mirror metallic coating, razor-sharp dark chrome reflection` | `Metallic=1.0`, `Roughness=0.03–0.08`, 搭配清晰暗部负补光环境板 | `blurry dull aluminum, noisy dirty reflection` |
| **液态金属**<br>Liquid Chrome / Mercury | 无固定纹理的流动曲面超高镜面反射，强烈扭曲环境亮暗条纹，常见于酸性/先锋科技视觉 | `molten liquid chrome metal surface, ultra-reflective fluid mercury specular curves` | `Metallic=1.0`, `Roughness=0.01–0.04`, 高对比条状 HDRI / 灯光条 | `matte clay gray, noisy rough metal` |

### 1.2 非金属、光学载体与印刷肌理（6 项）

| 材质工艺（中/英） | 物理机制与触感特征 | AI 生图核心 Token（EN） | 3D / Blender Principled BSDF 参考 | 负向避坑词（EN） |
|---|---|---|---|---|
| **陶瓷釉面**<br>Warm Glazed Ceramic | 浅色温润表层叠加平滑清漆反光，高光柔和润泽、边角微透柔和厚重感 | `warm glazed porcelain ceramic surface, soft lustrous clearcoat highlights` | `Roughness=0.35`（基体）+ `Coat Weight=0.8`, `Coat Roughness=0.06–0.12`, 轻度 SSS | `harsh cheap plastic shine, chalky raw plaster` |
| **长虹玻璃**<br>Fluted / Reeded Ribbed Glass | 竖向柱面棱纹规律拉伸并抽象化背后光影与轮廓，兼顾遮挡隐私与空间通透节奏 | `vertical fluted reeded architectural glass, rhythmic distorted light refraction behind ribs` | 真实竖向半圆柱阵列网格 + `Transmission=1.0`, `IOR=1.52`, `Roughness=0.08–0.18` | `flat clear windowpane, opaque white wall` |
| **磨砂半透**<br>Frosted Translucent Glass / PC | 细微表面散射柔化背后物体边界，透光不透形，营造轻盈朦胧的呼吸感 | `frosted translucent matte glass, soft diffused light transmission blurring background shapes` | `Transmission=0.85–1.0`, `Roughness=0.28–0.42`, `IOR=1.49–1.52` | `dirty muddy smudge, completely opaque gray` |
| **亲肤微磨砂**<br>Soft-Touch Micro-Matte Coating | 类硅胶/弹性体的哑光阻尼触感涂层，高光极宽极柔、不留指纹，常与冷金属搭配 | `soft-touch micro-matte elastomer finish, velvety ultra-soft diffuse specular roll-off` | `Metallic=0.0`, `Roughness=0.62–0.75`, `Sheen Weight=0.15–0.3` 增强微绒漫反 | `oily shiny plastic, harsh sticky glare` |
| **细腻胶片颗粒**<br>Fine Analog 35mm Film Grain | 微小随机银盐颗粒打破数码平滑塑料感，让纯色渐变与暗部具备摄影真实呼吸感 | `subtle organic 35mm analog film grain, fine tactile texture eliminating sterile digital sheen` | 后期合成阶段叠极微弱亮度关联颗粒（暗部/中调略明显、高光干净） | `heavy ugly digital ISO noise, sterile airbrushed plastic` |
| **油墨丝网 / 纸张叠印**<br>Screen-Print & Matte Paper Grain | 实体棉纸纤维与专色油墨叠印错位肌理，赋予平面设计可触摸的实体印刷温度 | `tactile uncoated cotton paper grain, matte spot-ink screen-print texture` | 仅用于 2D 平面/拼贴/Riso 风格，保持漫反射纸面无镜面高光 | `glossy 3D render, shiny laminated plastic` |

### 1.3 材质对撞公式（Material Contrast Pairing）

单一材质铺满全图极易显得廉价或像“白模塑料”。推荐从以下 **4 组经验证的物理反差配对**中择一：

- **冷硬金属 × 温润吸光**：`阳极氧化铝` + `亲肤微磨砂` 或 `浅胡桃木 / 亚麻织物`（科技硬件、桌面美学）
- **锋利精密 × 柔雾散射**：`CNC 倒角拉丝金属` + `磨砂半透 / 长虹玻璃`（音响、消费电子、建筑装置）
- **粗犷原生 × 润泽精致**：`清水混凝土` + `陶瓷釉面` 或 `PVD 镜面金属`（奢侈品静物、美术馆展陈）
- **通透折射 × 哑光承接**：`透明玻璃 / 焦散光斑` + `喷砂微哑石材 / 原生石灰台面`（香水、饮品、护肤品）

## 2. 建筑空间与棚拍展台肌理（8 项）

用于解决产品静物、建筑渲染与海报背景“空洞廉价或杂乱抢戏”的问题：

| 空间/展台肌理（中/英） | 视觉机制与功能 | AI 生图核心 Token（EN） | 典型搭配 |
|---|---|---|---|
| **清水混凝土**<br>Fair-Faced Architectural Concrete | 冷静克制的原生灰调、细微模板缝与气孔肌理，极佳的奢侈品与硬件低饱和背景 | `board-formed fair-faced architectural concrete wall, subtle mineral pores, calm neutral gray` | 材质对撞 `陶瓷釉面`、`阳极氧化铝`、`暖光格栅` |
| **格栅光影**<br>Slatted Louver Light Stripes | 建筑竖向格栅切割出的规律明暗条纹，用几何节奏代替繁杂道具 | `architectural slatted louver shadow stripes across matte wall, rhythmic linear light` | 极简产品摄影、建筑室内、时尚人像 |
| **悬挑体块**<br>Cantilevered Monolithic Volume | 违背重力直觉的轻盈悬浮几何体块，制造先锋建筑雕塑感与视觉张力 | `minimalist cantilevered architectural concrete plinth, crisp gravity-defying geometric overhang` | 高端展台、汽车/手表主视觉、品牌海报 |
| **体块穿插**<br>Interlocking Geometric Volumes | 少数克制的矩形/圆柱体块互相嵌套，构建多层次承载台面与纵深 | `interlocking monolithic stone and brushed metal geometric blocks, sculptural podium composition` | 消费电子、美妆瓶器、空间艺术装置 |
| **镜面地面延伸**<br>Subtle Reflective Floor Extension | 借微弱水膜或抛光石材地面倒影纵向拉长空间，增强仪式感而不抢主体 | `subtle dark polished stone floor reflection gently extending subject silhouette` | 暗黑硬件、黑金奢华、汽车/雨夜街景 |
| **极简无影展台**<br>Seamless Studio Cyclorama Sweep | 纯白、浅灰或深炭黑无缝弧面背景，彻底消除地平线硬切线，把 100% 视线锁给主体 | `seamless minimalist studio cyclorama sweep backdrop, clean horizon-free tonal gradient` | 苹果/博朗工业风、电商高端主图、3D 资产展示 |
| **漫射美术馆天光**<br>Museum Diffused Skylight | 顶部大面积均匀柔和自然天光配合素净墙面，建立画廊级克制秩序 | `quiet museum gallery space with soft overhead diffused architectural skylight` | 艺术展主视觉、极简家居、雕塑静物 |
| **去装饰化纯净边界**<br>Ornament-Free Pure Surface | 彻底砍掉冗余边框、假线条、无功能装饰花纹，只留材质本身与光影比例 | `strictly ornament-free minimalist architectural backdrop, zero decorative clutter` | 瑞士极简、现代品牌官网首屏、硬件主视觉 |

## 3. 色彩科学与高级配色机制（9 项）

| 配色机制（中/英） | 视觉原理与可控参数 | AI 生图 / 设计系统核心 Token（EN） | 避坑提示 |
|---|---|---|---|
| **60-30-10 比例法则**<br>60-30-10 Color Ratio | 60% 中性主基底 + 30% 辅助承托色 + ≤10% 高辨识强调色，锁死视觉秩序 | `strict 60-30-10 color balance, 60% neutral base, 30% secondary tone, 10% vivid accent` | 禁止三色均分 33% 互相争抢 |
| **单光谱克制**<br>Monochrome + Single Spectral Accent | 全画面纯黑白灰打底，仅保留单一高亮光谱色锁定焦点（如信号红/电光橙/克莱因蓝） | `achromatic monochrome charcoal and off-white base with one crisp signal accent color` | 强调色仅用于核心主体或关键指示点 |
| **色相偏移立体配色**<br>Hue-Shifted Light & Shadow | 亮部向暖色（黄/橙）偏移、暗部向冷色（青/靛紫）偏移，赋予色彩真实体积呼吸感 | `subtle color temperature hue shift, warm sunlit highlights and cool slate-blue shadows` | 杜绝暗部仅靠降低明度直接乘黑 |
| **分裂互补色**<br>Split-Complementary Harmony | 主色搭配其互补色左右两侧邻近色，既有撞色张力又避开红配绿式的刺眼俗气 | `refined split-complementary color harmony with controlled saturation hierarchy` | 必须压低其中两个色的饱和度以分主次 |
| **莫兰迪灰阶**<br>Desaturated Morandi Gray-Tinted | 在低饱和色相中统一掺入中性暖灰，营造静谧、治愈、低攻击性的高级绒面色调 | `muted desaturated Morandi gray-tinted palette, calm dusty sage, warm greige and soft clay` | 配合高/中调柔光，避免丢失局部明度反差导致发闷 |
| **青橙分离**<br>Cinematic Teal & Orange | 暗部与背景压向冷青蓝，高光与皮肤/主光源偏向暖琥珀橙，经典院线分离肤色法则 | `restrained cinematic teal-and-orange split toning, cool cyan shadows and warm amber highlights` | 切忌饱和度拉满成廉价滤镜；青色只压暗部背景 |
| **高调 / 低调明度键**<br>High-Key / Low-Key Value Lock | 通过明度重心（高调清透 vs 低调深邃）先行统一全局氛围（详见 `16` 第 2 节） | `high-key luminous palette` / `low-key deep charcoal palette` | 先过灰度缩略图测试，确保明度层级先于色相成立 |
| **色彩同化**<br>Color Assimilation (Bezold Effect) | 利用极细密线条、网格或噪点让相邻高反差色块在视觉上自然融合、柔化生硬边界 | `subtle fine texture and micro-line optical color assimilation unifying adjacent tones` | 适合丝网印刷、编辑插画与织物材质，不用于高清晰小号正文区 |
| **暗黑海拔提亮**<br>Dark Mode Surface Elevation | 在深色界面或暗调立体空间中，**不靠黑色重投影**，而是让越靠前的层级表面灰度越亮来拉开前后纵深（参考 Material 3 / Apple HIG） | `refined dark-mode surface elevation hierarchy, closer layers subtly lighter charcoal instead of heavy drop shadows` | 避免纯黑 `#000000` 配刺眼纯白 `#FFFFFF`，用深炭灰分层与 1px 微亮顶边 |

## 4. AI 视觉生成工程控制与反瑕疵指令（10 项）

直接挂接在 [08-agent-visual-design-system.md](08-agent-visual-design-system.md) 提示词组装模板的末尾（正向锁定 + 负向清理），显著降低 AI 出图的“廉价模板感”：

| 控制指令（中/英） | 解决什么 AI 通病 | 正向锁定词（EN） | 负向清理词（EN） |
|---|---|---|---|
| **零画布角标**<br>Zero Canvas Badges / Fake HUD | 防止生图模型自作聪明在四角加假相机参数、假品牌水印、装饰编号与假边框 | `completely clean borderless frame, pure subject and environment only` | `watermark, fake camera HUD, corner badges, faux technical spec text, frame border, logo stamp` |
| **质感去塑料化**<br>De-Plasticize CGI Surface | 消除默认 3D/AI 出图那种过于光滑、完美无瑕的廉价塑料球反光 | `authentic physical micro-imperfections, realistic micro-bevels, subtle natural surface roughness variation, fine 35mm film grain` | `smooth CGI plastic sheen, overly glossy sterile 3D render, airbrushed wax texture` |
| **主体占比控制**<br>Subject Frame Ratio Lock | 防止主体塞爆画面窒息，或过小淹没在杂乱背景中 | `subject occupying 55-65% of frame with generous intentional negative space` | `cramped tight crop, edge-to-edge cluttered framing` |
| **光源方向锁定**<br>Locked Single Key Direction | 杜绝画面里左右同时出现矛盾投影与多主光打架 | `single locked directional key light from upper-left 45 degrees, coherent shadow casting` | `multiple conflicting shadows, inconsistent multi-directional lighting` |
| **材质物理锚定**<br>Physical Material Anchoring | 用具体工艺词锁死表面反射率，禁止模型随机把金属渲染成亮面塑料 | `physically anchored matte anodized metal and soft-touch elastomer contrast` | `ambiguous generic shiny surface, accidental chrome reflection` |
| **色彩光谱收敛**<br>Spectral Palette Convergence | 限制全局色相数量在 2–3 种，杜绝 AI 泛滥的赛博彩虹霓虹溢色 | `strictly restrained 2-to-3 color palette, disciplined neutral base` | `chaotic rainbow neon spill, oversaturated multicolored glow, garish gradients` |
| **单一构图焦点锁定**<br>Single Visual Anchor Lock | 防止 AI 堆砌多个同等权重道具争夺第一视线 | `single dominant focal anchor, clean uncluttered background supporting subject` | `competing focal points, busy cluttered props, visual noise` |
| **镜头焦段显式指定**<br>Explicit Focal Length Control | 告别默认 50mm 呆板透视或广角贴脸毁形（联动 `14`） | `shot on 85mm telephoto prime lens, refined spatial compression, shallow depth of field` | `distorted wide-angle close-up warping, flat default viewport look` |
| **跨图系列一致性**<br>Cross-Series Consistency Lock | 多张 KV、产品详情页或分镜保持统一底色、机位高度、焦段与主光方向 | `consistent seamless studio backdrop, matching camera elevation, focal length, and key lighting across series` | `inconsistent style drift, changing lighting setup, mismatched color grading` |
| **文字区域后期留白**<br>Post-Production Typography Reserve | 避免 AI 直接渲染扭曲乱码中文/小号参数字，主动留出干净排版负空间 | `clean uninterrupted negative space reserved at top-left for post-production typography, zero embedded text` | `garbled text, misspelled typography, random AI letters, fake UI labels` |
