---
name: web-slides
description: >-
  Use this skill whenever the user asks to create an interactive HTML web presentation,
  web-based PPT, browser slide deck, or lecture slides modeled after ds.hltbit.top/2026
  (16:9 cqw responsive stage, step-by-step animations, dual-screen presenter view,
  whiteboard/annotation tools, and single-file offline HTML export).
---

# Web Slides · 交互网页演示文稿制作指南

本 Skill 用于生成**零外部依赖、双击即可离线放映**的 16:9 交互网页 PPT，完整复刻学院派视觉风格与教学级步进引擎。

## 核心特性（已内置在模板中）

- **16:9 `container-type: inline-size` + `cqw` 无损等比缩放**：无论全屏、窗口缩放还是演讲者缩略图，版式绝对对齐。
- **二维步进状态机 `(page, step)`**：支持 `data-step`（渐进显现不跳动）、`data-step-only`（同位帧切换）、`data-step-active`（代码/表格行高亮）以及 `window.DECK_HOOKS`（自定义滑块/SVG 互动实验）。
- **演讲者双屏模式（`P`）**：弹出深色控制台，实时同步当前页、下一步/下一页预览、计时器与 `data-notes` 演讲备注（兼容 `file://`）。
- **画笔批注（`B`）与点阵白板（`W`）**：支持相对坐标笔迹、撤销、清空；`T` 切换 4 套视觉主题；`Ctrl + P` 自动展开所有步骤导出高清 PDF。

---

## 制作流程

### 1. 策划结构与控制密度
- 根据主题规划 **8–15 页**幻灯片，遵循「**一页一核心问题**」原则。
- **防溢出与配色克制**：单页正文建议控制在 **120–240 字**以内（最多不超过 320 字）；每页卡片不超过 4 张，列表不超过 5 条，代码不超过 14 行。默认使用 `academic-navy`（学院深蓝 + 纯净纸白 + 克制陶土橙焦点），同组卡片保持统一主色，避免蓝/绿/橙混色拼接。内容过多时果断拆页，不要缩小字号硬塞。
- 为每一页编写 `data-notes`（演讲者提示词），方便演讲时按 `P` 查看。

### 2. 选择版式原语与交互方式
- 查阅 [版式原语与组件速查手册](./references/components.md) 选用合适的版式：
  - 封面 `.slide-cover` / 章节过渡 `.slide-section`
  - 对比与分栏 `.layout-2col` / `.layout-split-60-40` / `.card-grid`
  - 启发提示 `.callout-think`（「想一想」）、`.dialogue`（问答气泡）
  - 算法与结构演示：`.code-block` 逐行高亮、`.svg-stage` 分步点亮 SVG、`.data-table` 对比表
  - 至少为关键概念页设计 1 个互动实验或可视化演示（通过 `data-hook` + `DECK_HOOKS`）。

### 3. 基于模板组装单文件 HTML
- 读取 [单文件演示模板](./templates/deck-template.html)。
- 修改 `<title>` 与 `<main class="deck" data-deck-title="...">`。
- 替换 `<!-- SLIDES_START -->` 与 `<!-- SLIDES_END -->` 之间的 `<section class="slide">` 内容。
- 若有互动实验页，将对应 JS 逻辑写入 `/* HOOKS_START */` 与 `/* HOOKS_END */` 之间。
- 如需制作多份课件的汇总首页，可同步使用 [门户页模板](./templates/portal-template.html)。
- **禁止**引入任何外部 `http://` 或 `https://` CDN 脚本、样式或字体，确保完全离线可用。

### 4. 运行自动化校验（必须执行）
生成完成后，务必运行 [校验脚本](./scripts/validate_deck.py) 确认结构、步进编号、重复 ID、JS 语法与文字密度均无问题（`<skill-dir>` 为本 Skill 所在目录）：

```bash
python "<skill-dir>/scripts/validate_deck.py" "<输出文件.html>"
```

必须看到 `[PASS]` 且 `0 errors` 后再交付给用户，并附上常用快捷键提示（`→`/`Space` 步进、`P` 演讲者模式、`B` 画笔、`W` 白板、`T` 换肤、`F` 全屏、`O` 目录、`Ctrl+P` 导出 PDF）。
