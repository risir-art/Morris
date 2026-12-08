# CLAUDE.md — Morris 知识库协作说明

本文件供 VS Code 中的 Claude / Claude Code 读取。GitHub Desktop 用户只需提交并同步本仓库即可。

## 项目是什么

Morris 是「威廉·莫里斯与工艺美术运动」公开知识库。数据为唯一事实源，页面由脚本构建：

- `data/elements.json`：85 条知识元（id / label / type / definition / source_ids / confidence / verification / scope）
- `data/relations.json`：126 条关系（type / source / target / evidence）
- `data/sources.json`：54 条来源（id / type / title / author / year / library_url / url / note / scope）
- `data/summary.json`：统计口径（由 `scripts/build_data.py` 维护）
- `papers/`：19 篇论文 Markdown；`images/`：2 张馆藏图像

## 两个页面体系

| 页面 | 风格 | 数据注入 | 说明 |
|---|---|---|---|
| `index.html` / `mindmap.html` | Swiss Style 白底 | `scripts/build_site.py` | 原知识库索引与纯前端力导向图谱 |
| `workbench.html` | 深色工作台（AURORA 式） | `scripts/build_workbench.py` | 散点式动态图谱、分层筛选、详情检查器、监控面板、管线回放 |

两套页面并存，互不覆盖。`workbench.html` 是生成物，不要直接编辑。

## 修改工作台的正确顺序

1. 改样式 → `assets/workbench.css`
2. 改交互 → `assets/workbench.js`
3. 改页面结构 → `assets/workbench.template.html`（占位符：`/*__CSS__*/`、`/*__DATA__*/`、`/*__JS__*/`）
4. 改数据 → `data/*.json`（必要时同步 `scripts/build_data.py` 与 `data/summary.json`）
5. 重新构建与校验：

```bash
python scripts/build_workbench.py     # 生成 workbench.html
python scripts/build_site.py          # 如改了数据，同步重建 index.html / mindmap.html
python scripts/validate.py            # 必须通过：VALIDATION_OK
node --check assets/workbench.js      # JS 语法检查
```

## 硬约束

- 脚本只做机械工作：校验、索引、构建、导出待核材料；不判类型、不判关系方向、不判知识结构。
- 来源可回溯：每个知识元的 `source_ids` 必须指向 `sources.json` 中的 id。
- 关系无悬挂：关系的 source / target 必须是已存在的知识元 id；禁止自环。
- 置信度不自动推断：`confidence` 由 `verification` 记录给出，脚本不手填、不自动升级。
- 扫描件不做 OCR 补全，避免把推测冒充原文。
- 结构层（Topic → Theme → Dimension → Domain）多对多、可重叠；工作台回放只做确定性高亮，不自动生成结构。
- `workbench.html` 为单文件、零外部依赖，可直接双击用 `file://` 打开；不得引入 CDN 或需联网的资源。

## 协作方式

- **GitHub Desktop**：克隆本仓库后，提交并同步上述源文件与生成物；`workbench.html` 已纳入版本控制，同步后任意机器双击即可打开。
- **VS Code + Claude**：在本仓库目录打开对话，Claude 读取本文件后按「修改工作台的正确顺序」工作；改完运行校验命令再提交。

## 工作台实现要点（改动前先读）

- 节点是 `#nodeWorld` 内的绝对定位 DOM，`left/top` 写入的是**屏幕坐标**（`n.x * cam.k + cam.x`）。`#nodeWorld` 本身不得再加相机 transform，否则会二次缩放、整图向中心塌缩。
- 连线与高亮信号画在 `#baseCanvas` / `#signalCanvas` 上，坐标同样走 `toScreen()`。
- 初始化时 `presettle()` 先同步迭代若干轮力导向，再 `fitView()`，保证首帧就是稳定布局；之后 `alpha` 衰减继续微调。
- 碰撞处理 `separate()` 用标签宽度估算半宽（上限 132px），按重叠较小的轴做位置修正，防止节点框大面积压盖。
- 响应式断点：900px 隐藏左侧栏、详情变为覆盖层、监控面板保留「日志 + 统计」；760px 头部换行、导航下沉为可横向滚动一行；460px 收窄节点标签并隐藏阶段说明。
- 回放只做确定性高亮：`focusIds(t)` 按阶段返回应突出的知识元集合，不生成新关系、不改数据。
