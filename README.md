# Morris · 设计史论公开知识库

一个以「威廉·莫里斯与工艺美术运动」为主题的公开知识库。论文以 Markdown 形式保存，图像单独存放；同时提供 Swiss Style 索引页、可交互的散点式知识元动态图谱，以及带分层筛选、详情检查器与管线回放的深色知识元工作台。

## 仓库内容

- `papers/`：19 篇论文 Markdown。能提取文本层的论文保留正文；扫描件/加密文件仅在 YAML 中著录题录并注明「不可提取」，不臆造正文。
- `images/`：2 张 Europeana 馆藏图像（原始 JPEG）。
- `index.html`：Swiss Style 知识元索引页，支持关键词、类型、范围筛选。
- `mindmap.html`：纯前端散点式力导向知识元图谱，可拖拽、缩放、平移、悬停高亮、点击查看详情。
- `workbench.html`：深色知识元工作台（单文件、零外部依赖）。散点式动态图谱 + 分层筛选 + 详情检查器 + 监控面板 + 五阶段管线回放；可直接双击以 `file://` 打开。
- `assets/workbench.*`：工作台的样式、交互脚本与页面模板（源文件，改动后需重新构建）。
- `data/`：54 条来源、85 条知识元、126 条关系，含来源与知识元范围标签。
- `scripts/`：数据生成、页面构建与校验脚本，含 `build_workbench.py`。
- `CLAUDE.md`：VS Code 中 Claude / Claude Code 的协作约定与构建顺序。
- `docs/figures/`：索引页、动态图谱与统计图表截图。

## 规模与边界

| 类别 | 数量 |
|---|---:|
| 论文 PDF（转为 Markdown） | 19 |
| 图像著录 | 2 |
| 《世界设计史 II》章节 | 21（存于 WorkBuddy 资料库，未纳入本仓库） |
| 来源合计 | 54 |
| 知识元 | 85 |
| 关系 | 126 |

其中核心史论知识元 49 条、课程要求 4 条、版式/系统参照 12 条、系统方法 20 条。系统方法来自知识蒸馏手册、极光工作台与风格克隆资料，不与史论史料混同。

## 工作台操作

![MORRIS 知识元工作台](docs/figures/fig4_workbench.png)


| 操作 | 方式 |
|---|---|
| 平移 / 缩放 | 拖动空白处；滚轮或右上 `+ / −`；点击百分比回适配全图 |
| 选择 / 多选 | 单击节点；Shift 单击追加；Shift 拖动框选 |
| 查看详情 | 单击节点打开右侧检查器；双击或 Enter 聚焦并居中 |
| 筛选 | 左栏类型 / 谓词，顶部范围下拉；再次点击同一类型可取消 |
| 回放 | 播放沿「来源 → 知识元 → 关系 → 结构 → 呈现」推进；拖动时间轴或点阶段刻度跳转 |
| 快捷键 | `⌘/Ctrl + K` 搜索 · `Space` 播放暂停 · `F` 适配全图 · `Esc` 关闭浮层 |
| 导出 | 右上「更多 → 导出当前视图 JSON」，含相机、筛选与可见节点 |

窗口宽度小于 900px 时左侧栏收起、详情变为覆盖层，导航折到第二行；工作台仍可完整操作。


## 在线访问（GitHub Pages）

仓库已配置好 Pages 自动发布：`.github/workflows/pages.yml` 会在每次推送 `main` 后构建并部署整站（`enablement: true` 会自动开启 Pages，无需手动进 Settings）。

推送后地址为：

- 索引页：<https://risir-art.github.io/Morris/>
- 知识元工作台：<https://risir-art.github.io/Morris/workbench.html>
- 动态图谱：<https://risir-art.github.io/Morris/mindmap.html>

首次发布约需 1–2 分钟，可在仓库 **Actions** 标签页查看 `Deploy static site to GitHub Pages` 的运行状态。

## 核验

```bash
python3 scripts/validate.py          # 数据校验
node --check assets/workbench.js     # 工作台脚本语法
python3 scripts/build_workbench.py   # 重建 workbench.html
python3 scripts/build_site.py        # 重建 index.html / mindmap.html
```

校验输出：`VALIDATION_OK 来源可回溯 / 关系无悬挂 / 统计口径一致`。

## 协作

- **GitHub Desktop**：克隆后提交并同步；`workbench.html` 已纳入版本控制，同步后双击即可打开。
- **VS Code + Claude**：在本仓库目录打开对话，Claude 会读取 `CLAUDE.md`，按约定修改 `assets/` 源文件并重新构建、校验。

## 说明

本仓库只保存用户明确提供的论文与图像；版权责任由使用者自行确认。扫描件未做 OCR 补全，避免把模型推测冒充原文。
