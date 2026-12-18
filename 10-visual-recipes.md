---
title: "可复用视觉设计配方"
description: "扩展风格完整档案、分级来源、作品级参考图，以及任务导向的视觉配方、提示词骨架和风险"
updated: 2026-12-18
tags: [recipes, posters, character-design, prompt-engineering]
---

# 可复用视觉设计配方

> 配方提供可调的初始视觉权重，按交付物、主体和测试结果灵活调整。

## A. 扩展风格完整档案

档案的来源等级、字段和版权规则见 `09-style-taxonomy-and-relations.md`。作品页用于核对图像与 metadata；标有图像地址的条目使用机构提供的 IIIF 地址。角色海报、游戏视觉和 UI 等现代用途为设计转译，来源说明见各条目。

| key | 名称 | 主类型 | 主要来源 | 参考图 |
|---|---|---|---|---|
| constructivism | 俄罗斯构成主义 | historical_movement | Tate、MoMA、芝加哥艺术博物馆 | 2 |
| de_stijl | 风格派 | historical_movement | Tate、芝加哥艺术博物馆、V&A | 2 |
| art_nouveau | 新艺术运动 | historical_movement | Tate、芝加哥艺术博物馆 | 2 |
| art_deco | 装饰艺术 | historical_movement | Tate、V&A | 2 |
| pop_art | 波普艺术 | historical_movement | Tate、芝加哥艺术博物馆 | 2 |
| frutiger_aero | Frutiger Aero | visual_aesthetic | CARI、Microsoft Learn | 2 |
| glitch_art | 故障艺术 | visual_art_style | V2_、Stedelijk、芝加哥艺术博物馆 | 2 |
| surrealist_collage | 超现实主义拼贴 | visual_art_style | Tate、V&A | 2 |
| cutout_collage | 剪纸拼贴 | image_technique | Tate、Tate Modern | 2 |
| brutalist_graphic | 野兽派平面设计 | graphic_design_system | AIGA Eye on Design、Klim、Fonts In Use | 3 |
| anime_cel_film | 日系赛璐珞剧场版动画 | visual_art_style | Sakuga Blog、ufotable、Framed Ink | 1 |
| nextgen_anime_3d2d | 强风格化硬边赛璐璐三渲二（2D 原画还原 NPR） | image_technique | GDC Vault（Guilty Gear Xrd）、Blender Studio（Wing It!）、Orange | 1 |
| painterly_3d_arcane | 绘本笔触 3D 混合（Arcane 风格） | visual_art_style | Fortiche Production、Character Design References | 1 |
| comic_pop_3d2d | 美漫/波普印刷感三渲二（Spider-Verse 风格） | image_technique | fxguide（Spider-Verse 技术解析） | 1 |
| expressive_flat_sakuga | 平面表现派作画（Web系/无影平面动画） | visual_art_style | Sakuga Blog、Living Lines Library | 1 |
| hybrid_anime_pbr | 次世代二次元 Hybrid NPR/PBR（UE5 现代电影派） | visual_art_style | Unreal Engine Lumen、ACES Central、Physically Based | 1 |

### A01. 俄罗斯构成主义｜Russian Constructivism

- **类型与时期**：历史设计运动／平面设计体系；约 1915 年兴起于俄罗斯，1920 年代扩展至平面设计、摄影、出版与实用设计。
- **起源**：Tatlin 与 Rodchenko 等艺术家强调工业材料、技术组织与社会用途。MoMA 的 Rodchenko 资料记录了标准化抽象设计在书籍、海报和展览中的应用。
- **视觉语言**：单一主导对角线或放射轴线；不对称构图；楔形、圆环与矩形模块；粗重大字；摄影蒙太奇；红、黑、米白是常见组合而非必要条件。
- **材质与图像**：纸张油墨、套色印刷、摄影碎片、平面化色块；文字与图像共同形成明确动作方向。
- **适用与风险**：海报、活动视觉、编辑设计、角色战斗海报。避免多条竞争斜线、把红黑当成唯一条件，以及脱离历史语境使用宣传符号。
- **关系**：与 `bauhaus` 共享部分几何语言；可与 `brutalist_graphic` 组合；配方 `R04`。
- **来源说明**：历史、媒介与作品信息参考 T1 馆藏来源；角色与游戏应用为现代设计转译。

**可靠参考图**

| 作品 | 机构与权利 | 链接 |
|---|---|---|
| El Lissitzky《For Voice (Dlia golosa)》，1923 | 芝加哥艺术博物馆；ARS / VG Bild-Kunst 权利信息见藏品页 | [作品页](https://www.artic.edu/artworks/199109/for-voice-dlia-golosa) · [IIIF 图像](https://www.artic.edu/iiif/2/a1f38447-0a57-bc5e-933a-f737c5418d9d/full/843,/0/default.jpg) |
| Aleksandr Rodchenko《Rechevik. Stikhi (Orator. Verse)》，1929 | MoMA；图像使用条件见藏品页 | [作品页](https://www.moma.org/collection/works/16455) |

**来源**：[Tate：Constructivism](https://www.tate.org.uk/art/art-terms/constructivism)（T1）；[MoMA：Rodchenko 藏品](https://www.moma.org/collection/works/16455)（T1）；[芝加哥艺术博物馆：For Voice](https://www.artic.edu/artworks/199109/for-voice-dlia-golosa)（T1）。

### A02. 风格派｜De Stijl

- **类型与时期**：历史艺术／设计运动与构图方法；1917 年由 Mondrian 与 Van Doesburg 创办同名刊物并形成艺术圈，刊物持续至 1931 年。
- **起源**：从荷兰抽象艺术圈与《De Stijl》刊物发展而来，以新造型主义和严格水平、垂直几何关系为核心，并影响建筑与设计。
- **视觉语言**：正交结构、矩形比例、非对称平衡、空白节奏；红、黄、蓝与黑、白、灰用于区分平面和结构。
- **材质与图像**：平面色块、纸张、木材和工业板材；人物转译时把形态抽象为矩形与线性结构，同时保留身份轮廓。
- **适用与风险**：抽象海报、身份系统、角色属性卡、模块化 UI。不要把任意三原色网格都称为风格派；区分 Mondrian 的正交体系与 Van Doesburg 后期对角线实验。
- **关系**：与 `bauhaus` 共享部分几何语言；与 `art_nouveau` 的有机曲线形成对比；配方 `R09`（并可补充 `R01` 的几何参考）。
- **来源说明**：历史与藏品信息参考 T1 馆藏来源；UI 与角色卡应用为现代设计转译。

**可靠参考图**

| 作品 | 机构与权利 | 链接 |
|---|---|---|
| Piet Mondrian《Lozenge Composition with Yellow, Black, Blue, Red, and Gray》，1921 | 芝加哥艺术博物馆；藏品页标注 CC0 | [作品页](https://www.artic.edu/artworks/109819/lozenge-composition-with-yellow-black-blue-red-and-gray) · [IIIF 图像](https://www.artic.edu/iiif/2/25f660ee-f1db-d13b-42a5-56df97c98ba7/full/843,/0/default.jpg) |
| Gerrit Rietveld《The Red Blue Chair》 | V&A；馆藏版本为 1970 年制作，著名彩绘版本自 1923 年起；权利见藏品页 | [作品页](https://collections.vam.ac.uk/item/O142927/) · [IIIF 图像](https://framemark.vam.ac.uk/collections/2006AA6419/full/!1200,1200/0/default.jpg) |

**来源**：[Tate：De Stijl](https://www.tate.org.uk/art/art-terms/de-stijl)（T1）；[芝加哥艺术博物馆：Mondrian](https://www.artic.edu/artworks/109819/lozenge-composition-with-yellow-black-blue-red-and-gray)（T1）；[V&A：The Red Blue Chair](https://collections.vam.ac.uk/item/O142927/)（T1）。

### A03. 新艺术运动｜Art Nouveau

- **类型与时期**：历史艺术／设计运动；1890 年代发展，1900 年巴黎世界博览会扩大影响，第一次世界大战前达到高峰。
- **起源**：建筑、设计与视觉艺术中的国际性风格，以植物形态、流动线条和整体化装饰为特征，并与象征主义并行发展。
- **视觉语言**：藤蔓、花卉、长弧线与不对称轮廓；人物、文字与装饰边框相互嵌合；柔和绿、古金、米色、棕和酒红为常见转译色板。
- **材质与图像**：彩色石版印刷、纸张、金属、玻璃和珐琅；人物轮廓平面化，自然形态图案化，定制字体与装饰整体化。
- **适用与风险**：幻想肖像、角色插画、海报与书封。避免只叠加通用藤蔓笔刷，边框不得压迫面部与身份特征。
- **关系**：可与 `art_deco` 分层组合；与 `de_stijl` 的正交抽象形成对比；配方 `R02`。
- **来源说明**：历史、植物曲线与跨媒介特征参考 T1 馆藏来源；幻想角色应用为现代设计转译。

**可靠参考图**

| 作品 | 机构与权利 | 链接 |
|---|---|---|
| Alphonse Mucha《Zodiaque (La Plume)》，1896–1897 | 芝加哥艺术博物馆；公有领域作品，图像指定信息见藏品页 | [作品页](https://www.artic.edu/artworks/111986/zodiaque-la-plume) · [IIIF 图像](https://www.artic.edu/iiif/2/119dba14-acf2-cdcd-e9e6-b9cd38bc3aad/full/843,/0/default.jpg) |
| Alphonse Mucha《The Seasons》，1897 | 芝加哥艺术博物馆；公有领域作品，图像指定信息见藏品页 | [作品页](https://www.artic.edu/artworks/97439/the-seasons) · [IIIF 图像](https://www.artic.edu/iiif/2/cf64f14a-cc51-9a2d-2d9b-a882b504f222/full/843,/0/default.jpg) |

**来源**：[Tate：Art Nouveau](https://www.tate.org.uk/art/art-terms/art-nouveau)（T1）；[芝加哥艺术博物馆：Zodiaque](https://www.artic.edu/artworks/111986/zodiaque-la-plume)（T1）；[芝加哥艺术博物馆：The Seasons](https://www.artic.edu/artworks/97439/the-seasons)（T1）。

### A04. 装饰艺术｜Art Deco

- **类型与时期**：历史设计运动与平面设计体系；名称来自 1925 年巴黎国际现代装饰与工业艺术博览会，主要发展于 1920–1930 年代。
- **起源**：涉及家具、陶瓷、纺织、珠宝、玻璃、建筑与平面设计；既继承又反拨新艺术运动，并吸收立体主义、古代艺术和现代交通工具等影响。
- **视觉语言**：对称或放射构图、阶梯边界、扇形、折线、流线型轮廓；几何化大写标题；黑金只是配色之一，也可使用象牙白、浓绿、酒红和钴蓝。
- **材质与图像**：金属、漆器、玻璃、大理石、木饰面与彩色平版印刷；人物和物体可流线型化、几何简化。
- **适用与风险**：奢华海报、封面、编辑设计、收藏角色卡与产品视觉。避免把 Art Deco 缩减为黑金滤镜，或让扇形、阶梯和放射线同时争夺主体。
- **关系**：与 `art_nouveau` 可组合；与 `luxury` 有交叉但不等同；配方 `R02`、`R14`。
- **来源说明**：历史与跨媒介特征参考 T1 馆藏来源；角色卡应用为现代设计转译。

**可靠参考图**

| 作品 | 机构与权利 | 链接 |
|---|---|---|
| Cassandre《Normandie》，1935 | V&A；作品与图像使用条件见藏品页 | [作品页](https://collections.vam.ac.uk/item/O1405126/) · [IIIF 图像](https://framemark.vam.ac.uk/collections/2017KC2259/full/!1200,1200/0/default.jpg) |
| Philips《Superinductance model 634A》，1933–1934 | V&A；藏品页标注 Style: Art Deco；权利见藏品页 | [作品页](https://collections.vam.ac.uk/item/O371995/) · [IIIF 图像](https://framemark.vam.ac.uk/collections/2025PH9468/full/!1200,1200/0/default.jpg) |

**来源**：[Tate：Art Deco](https://www.tate.org.uk/art/art-terms/art-deco)（T1）；[V&A：Normandie](https://collections.vam.ac.uk/item/O1405126/)（T1）；[V&A：Philips 634A](https://collections.vam.ac.uk/item/O371995/)（T1）。

### A05. 波普艺术｜Pop Art

- **类型与时期**：历史艺术运动与视觉艺术风格；1950 年代在英国与美国出现，1960 年代达到高峰。
- **起源**：从电影、广告、包装、流行音乐和漫画等大众与商业文化中取材，以可复制、可识别和大众传播的图像挑战传统艺术题材。
- **视觉语言**：漫画分格、重复人物或商品、粗轮廓、对话气泡、高饱和与荧光色、广告式标题。
- **材质与图像**：丝网印刷、半色调网点、商业图像挪用、重复、套色偏移与色彩替换。
- **适用与风险**：角色海报、漫画、周边、社媒活动与专辑封面。不要只加网点而缺少大众媒介参照；名人、漫画和品牌图像需检查版权与肖像权。
- **关系**：可借用 `riso` 的有限专色与 `cutout_collage` 的分层技法；配方 `R03`。
- **来源说明**：历史、商业文化来源与印刷特征参考 T1 馆藏来源；角色周边应用为现代设计转译。

**可靠参考图**

| 作品 | 机构与权利 | 链接 |
|---|---|---|
| Andy Warhol《Marilyn Monroe (Marilyn)》，1967 | 芝加哥艺术博物馆；Warhol Foundation / ARS 权利信息见藏品页 | [作品页](https://www.artic.edu/artworks/150044/marilyn-monroe-marilyn) · [IIIF 图像](https://www.artic.edu/iiif/2/89255d96-36c4-e941-8b13-a1b165a07a49/full/843,/0/default.jpg) |
| Roy Lichtenstein《Whaam!》，1963 | Tate；作品与图像使用条件见藏品页 | [作品页](https://www.tate.org.uk/art/artworks/lichtenstein-whaam-t00897) |

**来源**：[Tate：Pop Art](https://www.tate.org.uk/art/art-terms/pop-art)（T1）；[芝加哥艺术博物馆：Marilyn](https://www.artic.edu/artworks/150044/marilyn-monroe-marilyn)（T1）；[Tate：Whaam!](https://www.tate.org.uk/art/artworks/lichtenstein-whaam-t00897)（T1）。

### A06. Frutiger Aero

- **类型与时期**：时代／数字视觉美学与材质语言。CARI 将主要关联期划分为 2000–2009；这是回溯性分类，不是当时统一的风格名称。
- **起源**：CARI 将名称解释为 Windows Vista 的 Aero 设计指南与 Adrian Frutiger 字体的组合；Microsoft 的一手设计文档用于核对 Aero 与 Vista 的关系。
- **视觉语言**：开放背景、充足留白、圆润图标、气泡、水滴和柔和圆角面板；天空蓝、青绿、白与青色；自然与科技并置。
- **材质与图像**：透明玻璃、水滴、液体、半透明塑料、明亮日光和柔和高光；Segoe UI 与 Frutiger 类人文主义无衬线作为历史参照。
- **适用与风险**：AI 角色、科技海报、界面概念和数字活动。不要把任意蓝绿渐变换名为 Frutiger Aero；透明材质不能牺牲可读性；与 Y2K 的铬金属和赛博时装区分。
- **关系**：与 `y2k` 有时代交集；可局部使用 `glass`；配方 `R05`。
- **来源说明**：术语与案例参考 T3 专题研究项目，Aero 一手背景参考 T2 Microsoft 文档；视觉维度结合案例归纳。

**可靠参考图**

| 参考集 | 来源与权利 | 链接 |
|---|---|---|
| Frutiger Aero Case Studies and Gallery | CARI；图库含第三方作品，复用前追溯原始权利人 | [专题与图库](https://cari.institute/aesthetics/frutiger-aero) |
| Windows Vista Aero Icons and Design Basics | Microsoft；产品界面与图标使用条件见网站条款 | [一手设计文档](https://learn.microsoft.com/en-us/windows/win32/uxguide/vis-icons) |

**来源**：[CARI：Frutiger Aero](https://cari.institute/aesthetics/frutiger-aero)（T3）；[Microsoft Learn：Icons (Design basics)](https://learn.microsoft.com/en-us/windows/win32/uxguide/vis-icons)（T2）。

### A07. 故障艺术｜Glitch Art

- **类型与时期**：视觉艺术风格与图像技法；属于当代模拟与数字媒体艺术实践，本库不指定单一起源年份。
- **起源**：V2_ 对 Rosa Menkman 的研究介绍将故障、编码与反馈等噪声 artifact 转化为理解媒介标准化和分辨率机制的方法。
- **视觉语言**：切片与错位、连续性中断、像素块、扫描线、RGB 通道分离、编码错误与信号反馈；保留一个可识别主体作为错误对照。
- **材质与图像**：压缩、文件格式、模拟信号、数字反馈、数据弯折与格式转换 artifact；关键文字保留清晰层。
- **适用与风险**：数字海报、音乐视觉、科幻、媒体艺术与动态身份。不要用随机噪点替代故障逻辑；动态作品控制闪烁；角色任务保留脸部与身份锚点。
- **关系**：可服务 `cyber`，也可与 `vapor` 组合，但两者都不是故障艺术的同义词；可借用 `cutout_collage` 的分层逻辑；配方 `R08`、`R11`。
- **来源说明**：媒介机制与艺术家研究参考 T1 机构来源；视觉分类与角色应用结合现代设计实践整理。

**可靠参考图**

| 作品 | 机构与权利 | 链接 |
|---|---|---|
| Rosa Menkman《A Vernacular of File Formats》，2010 | Stedelijk Museum Amsterdam；作品与图像使用条件见藏品页 | [藏品页](https://www.stedelijk.nl/en/collection/100175-rosa-menkman-a-vernacular-of-file-formats) |
| Jamie Fenton 访谈专题与早期视频故障图版《Perspectives on Instability》 | 芝加哥艺术博物馆；图版与文字权利见数字出版物页面 | [专题与图版](https://www.artic.edu/digital-publications/36/perspectives-on-instability/16/stability-isnt-everything-its-glitched-up-to-be-an-interview-with-jamie-fenton) |

**来源**：[V2_：Rosa Menkman 研究与驻地](https://v2.nl/blog/alex-adriaansens-residency-2021-rosa-menkman/)（T1）；[Stedelijk：A Vernacular of File Formats](https://www.stedelijk.nl/en/collection/100175-rosa-menkman-a-vernacular-of-file-formats)（T1）；[芝加哥艺术博物馆：Jamie Fenton 访谈](https://www.artic.edu/digital-publications/36/perspectives-on-instability/16/stability-isnt-everything-its-glitched-up-to-be-an-interview-with-jamie-fenton)（T1）。

### A08. 超现实主义拼贴｜Surrealist Collage

- **类型与时期**：视觉艺术风格与图像技法；超现实主义在 1924 年宣言中得到定义，V&A 的 1930 年代藏品提供拼贴实践案例。
- **起源**：超现实主义关注梦、无意识、意外与怪异经验；摄影蒙太奇通过自由联想把差异极大的图像组合起来。
- **视觉语言**：现实碎片构成不可能整体；人物、建筑和物品跨越空间组合；尺度错置、局部遮挡、一个核心视觉隐喻主导画面。
- **材质与图像**：明信片、地图、印刷纸张、照片、绘画、现成图像挪用；可结合 decalcomania，统一调色与光源用于融合异质素材。
- **适用与风险**：概念海报、专辑封面、编辑设计、世界观与幻想角色视觉。避免随机堆砌素材；历史照片、文化符号、人物肖像与素材版权需单独核对。
- **关系**：使用 `cutout_collage` 技法但不止于技法；可与 `editorial` 组合；配方 `R06`。
- **来源说明**：超现实主义、摄影蒙太奇与作品技法参考 T1 馆藏来源；当代海报应用为现代设计转译。

**可靠参考图**

| 作品 | 机构与权利 | 链接 |
|---|---|---|
| Roland Penrose《Elephant Bird》，1938 | V&A；藏品页明确标注 Surrealist 与 Collage；权利见藏品页 | [作品页](https://collections.vam.ac.uk/item/O127197/) · [IIIF 图像](https://framemark.vam.ac.uk/collections/2014HC9521/full/!1200,1200/0/default.jpg) |
| John Banting《Discussing Dress》，1937 | V&A；藏品页明确标注 Surrealism 与 Collage；权利见藏品页 | [作品页](https://collections.vam.ac.uk/item/O1069051/) · [IIIF 图像](https://framemark.vam.ac.uk/collections/2025PD1125/full/!1200,1200/0/default.jpg) |

**来源**：[Tate：Surrealism](https://www.tate.org.uk/art/art-terms/surrealism)（T1）；[Tate：Photomontage](https://www.tate.org.uk/art/art-terms/photomontage)（T1）；[V&A：Elephant Bird](https://collections.vam.ac.uk/item/O127197/)（T1）；[V&A：Discussing Dress](https://collections.vam.ac.uk/item/O1069051/)（T1）。

### A09. 剪纸拼贴｜Cut-out Collage

- **类型与时期**：图像制作技法与构图方法；拼贴形成于 20 世纪早期，Matisse 的剪纸作品集中于 1936–1954 年，是其中一种历史实践。
- **起源**：Tate 将 collage 定义为纸张、照片、织物与其他材料在支撑面上的排列和粘贴。本条目强调剪切、撕纸、叠层与轮廓，不要求超现实主义观念。
- **视觉语言**：剪切轮廓分层、素材遮挡与穿插、有机形与几何碎片、平涂或手绘色纸、有限色板。
- **材质与图像**：纸张、照片、织物、胶带、gouache 彩绘纸与扫描纹理；切割、撕裂、叠层、套印偏移；轻微接触阴影强化纸层。
- **适用与风险**：角色海报、zine、编辑设计、角色卡与独立游戏视觉。剪切边缘不能破坏头发、手指和服装轮廓；不要把所有边缘做成相同撕纸效果。
- **关系**：可与 `swiss`、`pop_art` 组合；配方 `R07`、`R03`。
- **来源说明**：拼贴定义与 Matisse 实践参考 T1 馆藏来源；角色卡与独立游戏应用为现代设计转译。

**可靠参考图**

| 作品或参考集 | 机构与权利 | 链接 |
|---|---|---|
| Henri Matisse《The Snail》，1953 | Tate；作品与图像使用条件见藏品页 | [作品页](https://www.tate.org.uk/art/artworks/matisse-the-snail-t00540) |
| Henri Matisse: The Cut-Outs 展览参考集 | Tate Modern；不同图版具有各自馆藏与权利信息 | [展览与图版](https://www.tate.org.uk/whats-on/tate-modern/exhibition/henri-matisse-cut-outs) |

**来源**：[Tate：Collage](https://www.tate.org.uk/art/art-terms/collage)（T1）；[Tate Modern：Henri Matisse: The Cut-Outs](https://www.tate.org.uk/whats-on/tate-modern/exhibition/henri-matisse-cut-outs)（T1）；[Tate：The Snail](https://www.tate.org.uk/art/artworks/matisse-the-snail-t00540)（T1）。

### A10. 野兽派平面设计｜Brutalist Graphic Design

- **类型与时期**：平面设计体系与视觉艺术风格；作为当代回溯性标签，本库不指定统一起源年份。
- **起源**：记录当代平面设计对原始字形、硬裁切、粗重结构与数字制作逻辑的强调。AIGA 对 Signifier 的报道提供将 Brutalist ethos、机器逻辑与字体史结合的专业案例。
- **视觉语言**：粗重网格、极端裁切、局部重叠、矩形块面、硬性分隔、原始或不规则大字；黑白灰可搭配纯 RGB 蓝或有限荧光色。
- **材质与图像**：纸张油墨、数字向量、Bézier 构造、印刷颗粒、套色偏移、低修饰拼贴；正文保持独立可读层级。
- **适用与风险**：实验海报、独立编辑、音乐封面、字体样张与文化活动。不要把难以阅读或随意丑陋当作定义；不要与建筑、网页野兽派或新野兽派 UI 合并。
- **关系**：可与 `constructivism`、`swiss` 组合；与 `brutal` 仅记录视觉相似；配方 `R04`。
- **来源说明**：参考 T2／T3 专业设计机构与案例，结合当代平面设计实践归纳视觉维度与应用场景。

**可靠参考图**

| 作品或参考集 | 来源与权利 | 链接 |
|---|---|---|
| Signifier — AIGA Eye on Design 专题图版 | Kris Sowersby / Klim Type Foundry；AIGA 文内标注 Courtesy Klim Type Foundry | [专题与图版](https://eyeondesign.aiga.org/a-typographic-cocktail-of-brutalism-and-early-computer-graphics-plus-a-dash-of-yves-klein/) |
| Signifier 字体与视觉资料 | Klim Type Foundry；字体、图版与图像权利见网站 | [作品页](https://klim.co.nz/retail-fonts/signifier/) |
| Wohnfühl Immobilien: Architects Wanted poster | bueroschwarz.design / Fonts In Use；标注 All Rights Reserved | [案例页](https://fontsinuse.com/uses/33869/wohnfuehl-immobilien-architects-wanted-poster) |

**来源**：[AIGA Eye on Design：Signifier](https://eyeondesign.aiga.org/a-typographic-cocktail-of-brutalism-and-early-computer-graphics-plus-a-dash-of-yves-klein/)（T2）；[Klim Type Foundry：Signifier](https://klim.co.nz/retail-fonts/signifier/)（T3）；[Fonts In Use：Architects Wanted poster](https://fontsinuse.com/uses/33869/wohnfuehl-immobilien-architects-wanted-poster)（T3）。

## B. 组合配方

### R01 — Swiss Grid × Bauhaus Geometry × Y2K Cyber Fashion

- 中文别名：国际主义平面设计 × 包豪斯几何 × Y2K 赛博时装拼贴。
- 主目标：角色主视觉与现代科技时尚感并存。
- 构图：瑞士网格负责信息区；人物区域允许非对称穿插。
- 几何：将发束、衣摆、肩线抽象成矩形、三角、圆弧模块，但保留人物轮廓。
- 色彩：深炭灰/冷白为底，钴蓝或冰青为强调色，银色只做材质点缀。
- 材质：局部铬金属、透明塑料、镭射反射；不要全画面金属化。
- 字体：大号无衬线标题 + 小号编号/注释；中文文字后期排版。
- 风险：网格与自由拼贴冲突。用分区而不是平均混合解决。
- Prompt skeleton: `character editorial poster, Swiss grid typography, Bauhaus geometric decomposition, Y2K cyber fashion accents, asymmetric layout, restrained chrome and translucent materials, preserve original character identity`.
- 档案参考：[Armin Hofmann《Silkscreen Portfolio》](https://www.artic.edu/artworks/228746/silkscreen-portfolio)；[Herbert Bayer《50 Years Bauhaus Exhibition Poster》](https://www.artic.edu/artworks/229987/50-years-bauhaus-exhibition-poster)。

### R02 — Art Nouveau × Art Deco × Fantasy Portrait

- 主目标：典雅、装饰性强、具有收藏肖像感。
- 构图：中心人物肖像，外围有机曲线边框；用 Art Deco 的阶梯/扇形结构建立边界。
- 色彩：古金、墨绿、酒红、象牙白；避免所有元素都使用金色。
- 材质：纸张、金箔、珐琅、细腻印刷纹理。
- 风险：边框过度复杂会压迫人物；人物脸部保持清晰。
- Prompt skeleton: `ornate fantasy character portrait, Art Nouveau organic floral framing, Art Deco geometric symmetry, refined antique gold accents, elegant negative space, preserve character identity`.
- 档案参考：[Mucha《Zodiaque》](https://www.artic.edu/artworks/111986/zodiaque-la-plume)；[Cassandre《Normandie》](https://collections.vam.ac.uk/item/O1405126/)。

### R03 — Pop Art × Risograph × Comic Collage

- 主目标：活泼、直接、强识别度。
- 构图：漫画分格或重复人物，主体与对话气泡分离。
- 色彩：限制在 3–5 个专色，允许套印错位。
- 材质：半色调网点、纸张颗粒、油墨叠色。
- 风险：网点不能覆盖眼睛、嘴部等表情关键区；文字最好后期制作。
- Prompt skeleton: `playful character poster, Pop Art comic halftone, Risograph spot-color overprint, bold outlines, layered comic collage, expressive pose`.
- 档案参考：[Warhol《Marilyn》](https://www.artic.edu/artworks/150044/marilyn-monroe-marilyn)；[Matisse《The Snail》](https://www.tate.org.uk/art/artworks/matisse-the-snail-t00540)。

### R04 — Constructivism × Brutalist Graphic

- 主目标：强烈、直接、具有运动感。
- 构图：单一主对角线或放射结构；大字作为图形，不要同时出现多个竞争焦点。
- 色彩：红、黑、白，最多增加一个强调色。
- 材质：纸张印刷、油墨磨损、轻微套色偏移。
- 风险：不要把所有元素倾斜；保持清晰的阅读方向。
- Prompt skeleton: `constructivist graphic poster, bold diagonal composition, red black cream palette, monumental typography, brutalist editorial structure, print grain`.
- 档案参考：[El Lissitzky《For Voice》](https://www.artic.edu/artworks/199109/for-voice-dlia-golosa)；[AIGA：Signifier 专题](https://eyeondesign.aiga.org/a-typographic-cocktail-of-brutalism-and-early-computer-graphics-plus-a-dash-of-yves-klein/)。

### R05 — Frutiger Aero × Glassmorphism

- 主目标：清澈、友好、乐观的未来科技感。
- 构图：大面积通透背景，少量漂浮玻璃物体，主体有足够呼吸空间。
- 色彩：天蓝、青绿、白色；控制彩虹渐变使用面积。
- 材质：透明玻璃、水滴、液体、柔和高光。
- 风险：玻璃拟态面板不能牺牲文字对比；避免过度模糊。
- Prompt skeleton: `optimistic futuristic visual, Frutiger Aero aesthetic, clear blue sky and aqua green, translucent glass bubbles, water droplets, soft sunlight, clean readable composition`.
- 档案参考：[CARI 图库](https://cari.institute/aesthetics/frutiger-aero)；[Microsoft Aero 设计文档](https://learn.microsoft.com/en-us/windows/win32/uxguide/vis-icons)。

### R06 — Surrealist Collage × Editorial Design

- 主目标：有概念、有叙事的艺术海报。
- 构图：杂志网格负责信息，超现实主体打破局部空间逻辑。
- 元素：选择一个核心隐喻物体，最多两个次级异质物体。
- 色彩：由主题决定，限制主色数量。
- 风险：不要随机堆砌素材；所有错位应服务一个可解释的概念。
- Prompt skeleton: `surrealist editorial collage, impossible scale relationships, conceptual visual metaphor, refined magazine grid, controlled negative space, tactile photographic cutouts`.
- 档案参考：[Penrose《Elephant Bird》](https://collections.vam.ac.uk/item/O127197/)；[Banting《Discussing Dress》](https://collections.vam.ac.uk/item/O1069051/)。

### R07 — Cut-out Collage × Swiss Typography

- 主目标：角色素材拆分后仍保持清晰、时尚的版式。
- 构图：人物剪影分层，标题按网格对齐；局部撕纸边缘形成节奏。
- 材质：纸张、扫描纹理、胶带、套印偏移。
- 风险：剪切边缘不能破坏头发、手指和服装轮廓。
- Prompt skeleton: `layered cut-paper character collage, Swiss editorial typography, torn paper edges, precise grid, overlapping cutout shapes, preserve silhouette and facial identity`.
- 档案参考：[Matisse《The Snail》](https://www.tate.org.uk/art/artworks/matisse-the-snail-t00540)；[Tate：The Cut-Outs](https://www.tate.org.uk/whats-on/tate-modern/exhibition/henri-matisse-cut-outs)。

### R08 — Glitch Art × Swiss Typography

- 主目标：有媒介实验感、但信息层级清晰的数字海报或音乐视觉。
- 构图：瑞士网格负责可读信息区；主体图像区施加受控的水平切片与信号错位。
- 几何：水平像素切片带、断裂模块与正交清晰文字锚点分区。
- 色彩：保留原图色彩，局部使用 RGB 通道分离（电光蓝、洋红、荧光绿）。
- 材质：压缩伪影、扫描线、信号反馈。
- 风险：脸部与关键身份锚点不得被破坏；重要文字放在独立未故障层；动态版控制闪烁频率。
- Prompt skeleton: `digital editorial poster, controlled Glitch Art horizontal slicing and subtle RGB channel shift, clean Swiss sans-serif typography grid on separate unglitched layer, preserve facial identity and readable hierarchy`.
- 档案参考：[Menkman《A Vernacular of File Formats》](https://www.stedelijk.nl/en/collection/100175-rosa-menkman-a-vernacular-of-file-formats)；[芝加哥艺术博物馆：Jamie Fenton 访谈](https://www.artic.edu/digital-publications/36/perspectives-on-instability/16/stability-isnt-everything-its-glitched-up-to-be-an-interview-with-jamie-fenton)。

### R09 — De Stijl × Swiss Grid

- 主目标：纯粹现代主义正交几何秩序与清晰信息排版并存。
- 构图：严格水平垂直黑线划分非对称矩形模块，瑞士无衬线信息紧贴网格边线对齐。
- 色彩：红、黄、蓝三原色配纯白与黑，绝不加渐变。
- 材质：平涂哑光色块与无涂布纸张。
- 风险：不要引入多余斜线或厚重纹理；角色属性卡需保留角色脸部与轮廓识别。
- Prompt skeleton: `modernist graphic poster, De Stijl orthogonal black grid and asymmetric primary color rectangular planes, crisp Swiss sans-serif typography aligned to grid borders, generous white space, flat matte print finish`.
- 档案参考：[Mondrian《Lozenge Composition》](https://www.artic.edu/artworks/109819/lozenge-composition-with-yellow-black-blue-red-and-gray)；[Armin Hofmann《Silkscreen Portfolio》](https://www.artic.edu/artworks/228746/silkscreen-portfolio)。

### R10 — Guochao × Minimalism × Editorial

- 主目标：克制、高级、有文化呼吸感的当代新中式视觉。
- 构图：大面积暖宣纸留白居中承载单一主体或东方意象，配精致编辑风宋体/衬线层级。
- 色彩：暖米白、炭墨黑配朱砂红或天青单一点缀。
- 材质：宣纸纤维、水墨晕染、细微印章压印。
- 风险：严禁龙纹、祥云、窗格满屏堆砌；文化符号需考据准确。
- Prompt skeleton: `contemporary neo-Chinese editorial poster, minimalist composition with generous warm rice-paper negative space, restrained cinnabar red seal accent and subtle ink-wash motif, refined calm luxury atmosphere, preserve subject identity`.
- 档案参考：[Wikipedia：Guochao](https://en.wikipedia.org/wiki/Guochao)；[Wikipedia：Shan shui](https://en.wikipedia.org/wiki/Shan_shui)。

### R11 — Cyberpunk × Glitch Art × Kinetic Typography

- 主目标：高张力、具媒介实验感的游戏主视觉或电音海报。
- 构图：暗夜赛博主体搭配动势排版路径，边缘区域施加受控水平像素切片。
- 色彩：深靛夜色、霓虹青、电光洋红与局部荧光点缀。
- 材质：湿润反光地面/玻璃、CRT 扫描线、全息 HUD 光晕。
- 风险：人物脸部与眼睛严禁施加故障扭曲；动态版控制闪烁频率。
- Prompt skeleton: `futuristic cyberpunk key visual, dramatic neon cyan and magenta rim lighting on dark night backdrop, dynamic kinetic typography rhythm, localized Glitch Art horizontal pixel slicing at edges only, crisp undistorted facial identity`.
- 档案参考：[Menkman《A Vernacular of File Formats》](https://www.stedelijk.nl/en/collection/100175-rosa-menkman-a-vernacular-of-file-formats)；[Art of the Title](https://www.artofthetitle.com/)。

### R12 — Bauhaus × Risograph × Editorial

- 主目标：兼具几何理性与模拟印刷温度的文化展海报或独立书封。
- 构图：包豪斯圆/三角/方基础几何构成配合杂志多栏网格与宽裕纸边。
- 色彩：限制 3 种 Riso 荧光专色（荧光红、孔版钴蓝、向日葵黄）印于暖米白纸底。
- 材质：无涂布米白纸纹、大豆油墨网点与轻微套印错位。
- 风险：专色不超过 3 种，避免叠印浑浊。
- Prompt skeleton: `Bauhaus geometric exhibition poster printed in Risograph style, elementary circles triangles and squares, 3-spot fluorescent soy-ink overprint with subtle misregistration, warm uncoated cream paper texture, clean editorial typography grid`.
- 档案参考：[Herbert Bayer《50 Years Bauhaus》](https://www.artic.edu/artworks/229987/50-years-bauhaus-exhibition-poster)；[Wikipedia：Risograph](https://en.wikipedia.org/wiki/Risograph)。

### R13 — Bento Grid × Dark Mode × Glassmorphism

- 主目标：现代低眩光、信息密度高的 AI/SaaS 产品发布页与功能展示 UI。
- 构图：深炭灰底上的等间距圆角模块卡片，仅 1–2 张核心主卡使用轻微毛玻璃高亮。
- 色彩：深石墨炭灰、浅一度石板灰、清晰灰白文字与单一电光强调色。
- 材质：哑光深色界面表面、局部磨砂玻璃与 1px 细描边。
- 风险：毛玻璃卡片文字须检查 WCAG 2.2 对比度（≥ 4.5:1）；不要把所有卡片都做成半透明。
- Prompt skeleton: `modern dark-mode SaaS bento grid UI showcase, modular rounded cards on deep charcoal background, subtle 1px hairline borders, one hero translucent frosted glass card with soft ambient glow, crisp high-contrast hierarchy`.
- 档案参考：[Bento Grids](https://bentogrids.com/)；[NN/g：Glassmorphism](https://www.nngroup.com/articles/glassmorphism/)。

### R14 — Art Deco × Cinematic Photorealism × Luxury

- 主目标：仪式感强、具有大片质感的典藏角色卡或高端品牌海报。
- 构图：电影级明暗布光中心肖像，外围配精致阶梯状 Art Deco 金属细线边框。
- 色彩：曜石黑、深祖母绿或午夜蓝，配克制香槟古铜金（初始占比约 10%）。
- 材质：35mm 胶片颗粒、拉丝金属细线、天鹅绒与漆面纵深感。
- 风险：避免全画面滥用金色显廉价；边框细线不得切割人物面部。
- Prompt skeleton: `collector edition luxury poster, cinematic photorealistic chiaroscuro portrait with subtle 35mm film grain, framed by refined Art Deco stepped geometric brass linework on obsidian black and deep emerald backdrop, restrained champagne gold accents`.
- 档案参考：[Cassandre《Normandie》](https://collections.vam.ac.uk/item/O1405126/)；[ShotDeck](https://shotdeck.com/)。

### R15 — Y2K × Acid Graphics × Vaporwave

- 主目标：高辨识度、Z 世代审美的潮流专辑封面或音乐节主视觉。
- 构图：粉紫日落渐变背景承载居中 Y2K 主体，局部点缀液态铬金属酸性字体与星光。
- 色彩：粉紫/青色暮光渐变、冰银铬金属与局部酸性荧光绿。
- 材质：抛光液态铬、半透明虹彩塑料与细微 VHS 扫描线。
- 风险：蒸汽波复古符号最多取 1–2 个，避免廉价梗图堆砌；保持标题可读。
- Prompt skeleton: `Y2K acid-graphics album cover, dreamy vaporwave pastel pink and cyan gradient backdrop, localized liquid chrome typography accents and translucent iridescent shapes, subtle retro scanlines, bold centered silhouette`.
- 档案参考：[Wikipedia：Y2K aesthetic](https://en.wikipedia.org/wiki/Y2K_aesthetic)；[Tokyo TDC](https://tokyotypedirectorsclub.org/)。

### R16 — Japanese Minimalism × Organic × Handdrawn

- 主目标：温润治愈、具有人文手工温度的书籍封面、文创包装或独立游戏宣传图。
- 构图：日式“間”大留白非对称平衡，由一处精致手绘植物或角色插画锚定视觉焦点。
- 色彩：暖和纸白、炭墨黑、鼠尾草绿与柔和陶土红。
- 材质：手工和纸纤维、水粉与墨线手绘笔触。
- 风险：锁定单一手绘画材避免画风割裂；用和纸纹理与自然窗光避免极简显得冰冷。
- Prompt skeleton: `Japanese minimalist editorial cover, generous serene Ma negative space on warm handmade washi paper, single expressive hand-drawn ink and gouache botanical illustration, muted sage green and terracotta tones, soft diffused natural daylight`.
- 档案参考：[Wikipedia：Ma (negative space)](https://en.wikipedia.org/wiki/Ma_(negative_space))；[Wikipedia：Wabi-sabi](https://en.wikipedia.org/wiki/Wabi-sabi)。

### R17 — Japanese Cel Anime Film × Cinematic Staging

- 主目标：具备剧场版电影感、空气纵深与清晰视觉重心的二次元动画镜头或关键帧。
- 构图：85mm 中长焦电影压缩、15%–20% 暗前景框景、三分线清透角色剪影与充裕“間”留白。
- 色彩：60% 冷调空气靛蓝/青灰 + 30% 中性建筑环境 + 10% 暖橙/金逆光分离。
- 材质：2 档干净赛璐珞平涂、受光消隐的彩色线稿（色トレス）、手绘水粉美术背景与克制动画撮影（Light Wrap + Z-Depth 空气雾）。
- 风险：严禁默认 3D 塑料高光或全屏泛白糊雾；保留角色身份与干净面部明暗。
- Prompt skeleton: `theatrical Japanese cel anime film still, 85mm telephoto cinematic staging with dark foreground framing and generous Ma negative space, 2-band clean cel-shaded character with tinted colored linework, warm sunset rim light with subtle Light Wrap against cool twilight painterly background, crisp silhouette, high-craft anime compositing`.
- 档案参考：[Sakuga Blog](https://blog.sakugabooru.com/)；[Framed Ink](https://designstudiopress.com/products/framed-ink)；[ufotable](https://www.ufotable.com/)。

### R18 — Stylized Hard-Cel 3D-to-2D × Cinematic Camera Staging

- 主目标：高风格化 2D 原画还原派三渲二（区别于主流无描边 Hybrid NPR/PBR），兼顾 3D 空间运镜自由度与 2D 赛璐璐脆劲。
- 构图：动机化 3D 运镜（前景揭示/缓推）服从 2D 剪影可读性；角色 on-2s、相机 on-1s 分拍。
- 色彩：清透 Standard/受控二次元色域，暗部色相偏移（非乘黑）配明确边缘光分离。
- 材质：平滑自定义面部法线、1D 阶梯赛璐珞阴影、按距衰减稳定彩色 Line Art、硬边发丝高光，零 PBR 塑料反光。
- 风险：必须做连续帧线稿防闪烁（Anti-Flicker）与无动机相机抖动审计。
- Prompt skeleton: `next-gen anime 3D-to-2D NPR render in the craft of Guilty Gear Xrd and modern cel animation, smoothed facial normals with crisp 2-band hue-shifted cel shadow ramp, stable distance-tapered tinted line art, dramatic telephoto cinematic framing with dark foreground occlusion and warm rim light, zero plastic PBR specular`.
- 档案参考：[GDC Vault：Guilty Gear Xrd](https://www.gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The)；[Blender Studio：Wing It!](https://studio.blender.org/projects/wing-it/)；[Studio Orange](https://www.orange-cg.com/)。

### R19 — Painterly 3D Hybrid × Theatrical Chiaroscuro

- 主目标：兼顾雕塑感立体演技与手绘油画/水粉温度的次世代绘本 3D 动画剧照与角色特写。
- 构图：舞台建筑框景、85mm 电影浅景深与强明暗对照（Chiaroscuro）。
- 色彩：深曜石青与冷影对撞暖琥珀主光，辅以单一克制霓虹/绯红点缀。
- 材质：方向性手绘油画/水粉笔触贴图、哑光雕塑感皮肤与 2D 手绘烟雾光效，无均一粗黑描边。
- 风险：严禁全屏油画滤镜糊掉眼球高光与微表情；笔触尺度随景别适配。
- Prompt skeleton: `painterly 3D animated film still inspired by Fortiche craft, 3D sculpted character forms wrapped in visible directional gouache and oil brushstroke textures, dramatic theatrical chiaroscuro lighting with volumetric dust shaft, cool deep teal shadow versus warm amber rim, hand-painted 2D smoke wisps, shallow 85mm cinema depth of field, no uniform black outlines`.
- 档案参考：[Fortiche Production](https://forticheprod.com/)；[Character Design References](https://characterdesignreferences.com/)；[Team Deakins](https://www.rogerdeakins.com/)。

### R20 — Graphic Comic Pop 3D-to-2D × Constructivist Diagonal

- 主目标：高潮酷感、强动势与印刷质感并存的美漫波普三渲二动作镜头或主视觉。
- 构图：单一构成主义主导对角线动作轴配夸张强制透视与利落图底分离。
- 色彩：深墨靛蓝、信号绯红、印刷青与电光黄点缀于暖纸底。
- 材质：受光区 Ben-Day 半色调网点、暗部手工钢笔排线、仅失焦背景带轻微 CMYK 错位、可变粗细墨线轮廓。
- 风险：眼睛与面部核心区严禁覆盖网点或 RGB 色差；不与重度高斯动态模糊混用。
- Prompt skeleton: `stylized graphic comic 3D-to-2D action frame inspired by Spider-Verse, single bold diagonal action composition, crisp Ben-Day halftone highlights and pen cross-hatching shadows, subtle CMYK chromatic offset on out-of-focus background only, expressive variable ink outlines, clean legible eyes and face, vivid print-ink contrast`.
- 档案参考：[fxguide：Spider-Verse](https://www.fxguide.com/fxfeatured/why-spider-verse-has-the-most-inventive-visuals-youll-see-this-year/)；[Tate：Pop Art](https://www.tate.org.uk/art/art-terms/pop-art)。

### R21 — Expressive Flat Sakuga × Kinetic Graphic

- 主目标：极致剪影张力、弹性动势与潮流平面感兼备的无影作画 MV 或角色主视觉。
- 构图：大胆几何留白与单一动势弧线，融合大字动态排版。
- 色彩：严格锁定 3–4 平面专色（如暖白、深墨蓝、朱红、酸黄点缀）。
- 材质：纯平哑光色块与富弹性数字墨线，零写实 3D 光影，可配冲击帧节奏。
- 风险：省去立体阴影后剪影与时间间距必须过硬；控制冲击帧闪烁频率。
- Prompt skeleton: `expressive flat sakuga anime key visual, shadowless graphic color blocks with elastic expressive ink linework, dynamic kinetic typography integrated into generous negative space, limited 4-color palette of off-white ink-navy vermilion and acid yellow, crisp silhouette design, zero 3D plastic shading`.
- 档案参考：[Sakuga Blog](https://blog.sakugabooru.com/)；[Living Lines Library](https://livlily.blogspot.com/)。

### R22 — Hybrid Anime PBR × Trendy Urban Graphic（潮流都市次世代二次元）

- 主目标：当代次世代二次元游戏过场、都市潮流短片与 AI 视频主流质感（完整四段解耦与视频连续性模块见 `18-nextgen-anime-character-and-hybrid-pbr.md`）。
- 构图：有力建筑形体、明确色块与有秩序的图形标识/广告面板，前中后三层纵深清晰，主体周围留有呼吸空间。
- 色彩：ACES 电影中性偏冷中间调、整体饱和度受控，仅以局部彩色实景灯光建立焦点（避免多色霓虹互抢）。
- 材质：二次元柔和渐变角色着色 + 轻微 SSS（**无硬边 cel-shading、无粗黑描边、无真人毛孔**）；环境精准区分玻璃、金属、混凝土、塑料、涂装与布料 PBR 粗糙度；雨后可选局部潮湿地面与光束浮尘。
- 风险：严禁混入硬边赛璐璐或滑向油腻蜡质真人脸；视频生成必须追加防面部漂移、发束跳变与曝光跳变约束。
- Prompt skeleton: `UE5-inspired next-generation real-time anime cinematic rendering, contemporary Japanese anime character integrated into a physically grounded urban environment, fashionable street-inspired art direction and bold graphic color blocking, soft gradient anime shading with subtle subsurface scattering and clean readable eyes, Lumen-style global illumination with motivated cool-white practical fixtures and localized colored accent lights, distinct PBR roughness for glass metal concrete and clothing, ACES cinematic tone mapping with gentle highlight roll-off and restrained bloom, no hard cel-shading blocks, no thick black cartoon outlines, no photorealistic skin pores`.
- 档案参考：[Unreal Engine Lumen](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine)；[ACES Central](https://acescentral.com/)；[Physically Based](https://physicallybased.info/)。

### R23 — Hybrid Anime PBR × Clean Modern Architectural（清透现代建筑次世代二次元）

- 主目标：干净、通透、优雅且具沉浸感的现代建筑/交通空间次世代二次元短片、宣传图与 AI 视频关键帧。
- 构图：车站大厅或商业交通空间的宽敞尺度、通畅视线、清晰建筑透视与前中后景纵深。
- 色彩：中性偏冷的清透色彩平衡、克制点缀色与自然曝光，高光柔和压缩保留白色灯具与浅色表面层次。
- 材质：玻璃兼具透明度与克制反射、金属栏杆/石材/瓷砖保留细微粗糙度纹理，角色皮肤/头发/布料高光比建筑反光表面更柔和；禁止整片干地面变纯镜面。
- 风险：严禁硬边赛璐璐、粗黑描边、浓雾与过度锐化；镜头运动须保持建筑结构与透视连续不扭曲。
- Prompt skeleton: `UE5-inspired next-generation real-time anime cinematic rendering, refined modern Japanese anime character inside a spacious contemporary station concourse, clean modern aesthetics and airy spatial depth, soft gradient anime shading with smooth shadow transitions and clear readable facial planes, Lumen-style global illumination with cool-white practical fixtures and balanced ambient fill, distinct PBR glass metal stone and tile materials with controlled reflections, faint atmospheric haze, ACES cinematic tone mapping with gentle highlight compression and restrained bloom, no hard cel-shading blocks, no thick black outlines, no photorealistic skin pores`.
- 档案参考：[Unreal Engine Lumen](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine)；[ACES Central](https://acescentral.com/)；[Physically Based](https://physicallybased.info/)。

## C. 角色海报配方通用约束

- 身份锁定：保留发型、发色、瞳色、脸型、服装轮廓、配饰与角色标志。
- 画面层级：人物 > 主标题 > 次级信息 > 装饰。
- 文字准确性：模型生成文字不作为最终排版依据。
- 视觉密度：每个区域只允许一个主导逻辑；不要让网格、拼贴、装饰边框同时争夺主导。
- 适配性：人物立绘、海报、封面和 UI 需要不同的版式方案，不可直接复用同一提示词。
