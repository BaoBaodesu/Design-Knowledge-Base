# 个性化设计记忆

公共风格和配方来自本库。个人记忆由独立私库保存，通过 `scripts/design_memory.py` 读取。Python 3.10 及以上可运行。

## 查询与采用

CLI 先采用 `--memory-dir`，其次读取 `DESIGN_MEMORY_DIR`，否则在本库同级及用户主目录查找独立私库。选定目录为空时 `query` 返回 `absent/public_only`，继续公共流程。查询可同时指定系列和旧作。

```text
python scripts/design_memory.py query --medium video --context explainer --series column --ref-query 发布片 --at-ms 3000
python scripts/design_memory.py query --medium video --work-id launch --clip-id push --dimensions transition
```

逐维采用本次明确要求、系列锁定项、范围匹配的个人软倾向和本题默认。参考范围明确时直接落到 brief；片段时间码和依据进入参考观察。八维为 `layout geometry palette typography materials motion pacing transition`。公库的图像处理与灯光并入 `materials`，声音仍为作品备注。只有现行工作流本就要求比较方向时，才用贴合、进化、破格三个方向拓展候选。最适合内容的方案获得推荐。

片段用源视频毫秒数表示，左闭右开。素材相对路径以 `PROJECTS_ROOT` 为根，也可在私库被 Git 忽略的 `.projects-root.local` 中写一行本机根目录。只在当前设备能读到文件时返回相对路径。仅已登记的作品 ID、确切标题或唯一别名可以找回甲方强制案例。NDA 案例在查询中只返回脱敏 ID。查询输出可能传入模型上下文。预算包含最终 JSON，最多 1,200 估算 tokens；必需项超预算时定向按维度重查。

## 初始化、预览和写入

```text
python scripts/design_memory.py init --memory-dir <私库目录> --apply
python scripts/design_memory.py ingest --delta <最终草稿.jsonl>
python scripts/design_memory.py ingest --delta <最终草稿.jsonl> --baseline <预览值> --apply
python scripts/design_memory.py lint
python scripts/design_memory.py distill --rebuild --apply
```

初始化后可将私库设为独立 Git 仓。CLI 不联网或推送。提议排除某项时，为每个被排除的草稿传一次 `--exclude <草稿ID>`，先重新预览。甲方强制更正可用 `--origin client_forced`。预览包含完整私有变更，分享时只整理获准的字段。重复导入同一快照无需新增修订。

项目反馈先留观察草稿。结案时将同作品的最终判断收敛成一件作品的一条 `work_final` 草稿，再交给 CLI。观察文本和未确认的推断无需送入 CLI。每行最终草稿是 `id/kind/key/payload`，`id` 用于逐项确认，`key` 为作品、硬规则或系列 ID。也可单用 `--work <JSON>`，把 `work_id` 加到下例的作品负载中。

```json
{"id":"sample","kind":"work_final","key":"launch","payload":{"title":"发布片","date":"2026-12-01","medium":"video","context":"explainer","nda":false,"origin":"personal","aliases":[],"dimensions":{"transition":"主体位置连续"},"assets":{"cut":{"path":"launch/cut.mp4","duration_ms":15000}},"clips":[{"clip_id":"push","asset_ref":"cut","start_ms":3000,"end_ms":5100,"dimensions":["transition"],"reason":"切镜保持主体位置"}],"votes":[]}}
{"id":"rule","kind":"hard_rule","key":"strobe","payload":{"active":true,"rule":"避开频闪","dimension":"transition","scope":{"medium":"video","context":"*"}}}
{"id":"series","kind":"series_spec","key":"column","payload":{"strictness":"lock_skeleton","locked_dimensions":{"layout":"专栏版式"},"variable_slots":{"palette.bg":"深蓝"},"anchor_works":["launch"]}}
```

每张票包含 `subject`（如 `transition/card-push`）、`scope`（`medium/context`）、`verdict`（`like/dislike`）、`observed_on` 与 `reason`，可选更低权重的 `origin`。媒介可用 `video/poster/ui/brand/other`，情境可用 `game_ua/explainer/social_short/character_poster/brand_film`。用户确认能泛化时才用 `*`。一次项目例外留在 brief，同作同主体同范围只有最终判断才计票。

## 重放与蒸馏

`feedback-log.jsonl` 是唯一事实来源。每条确认记录加修订号、确认日和前版摘要。重复项去重，同键同版内容不同会报告冲突。应用按预览基线提交日志，L1～L3 视图可从日志恢复；查询从确认日志计算，写入中断也能取到同一批记录。同一日可重建并比较派生文件。 `distill --as-of YYYY-MM-DD` 用于本地历史预览。

按作品来源采用 1、1/2、0 的票权。正负支持量分别对 `票权 × 180 / (180 + 票龄天数)` 求和。分数用 `(正支持−负支持)/(2+正支持+负支持)`。同方向有至少两件作品、未衰减权重至少 2、分数绝对值至少 1/3 才进入软偏好或软避用。其他条目继续观察。硬规则单独通过明确变更启用或解除。
