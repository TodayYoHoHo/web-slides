# Web Slides

> 零外部依赖、双击即可离线放映的 **16:9 交互网页 PPT** 制作模板与 Antigravity Skill。

---

## 核心特性

- **16:9 无损等比自适应**：基于 CSS Container Queries（`container-type: inline-size` 与 `cqw` 单位），无论是电脑全屏、手机、投影仪还是演讲者双屏缩略图，排版与字号均像素级等比缩放。
- **二维步进状态机 `(page, step)`**：
  - `data-step="k"`：渐进显现，未到达步骤时使用 `visibility: hidden` 占位，布局绝不跳动。
  - `data-step-only="k"`：同位帧切换，适合算法分步状态图。
  - `data-step-active="k"`：代码逐行高亮、表格行聚焦。
  - `window.DECK_HOOKS`：支持挂钩自定义交互实验（如滑块、动态可视化）。
- **双屏演讲者模式（`P`）**：兼容 `file://` 与 `http://`，深色控制台实时同步当前画面、下一步/下一页预览、演讲计时器与 `data-notes` 演讲备注。
- **画笔批注（`B`）与点阵白板（`W`）**：采用归一化坐标存储笔迹，窗口缩放不偏移；支持撤销与清空。
- **4 套纯净视觉主题（`T`）**：`academic-navy`（默认学院深蓝）、`editorial-pine`（宣纸松绿）、`minimal-ink`（极简黑白）、`dark-slate`（深蓝暗夜）。
- **一键导出 PDF（`Ctrl + P`）**：自动展开所有步进动画并按 16:9 分页打印。

---

## 快捷键速查

| 按键 | 功能 | 按键 | 功能 |
| :--- | :--- | :--- | :--- |
| `→` / `Space` / 点击 | 下一步 / 下一页 | `←` / `Backspace` | 上一步 / 上一页 |
| `R` / `A` | 重播本页 / 展开本页全部 | `O` / `M` | 打开目录弹窗快速跳页 |
| `P` | **双屏演讲者模式** | `B` / `W` | **画笔批注** / **点阵草稿白板** |
| `T` | 切换 4 套视觉主题 | `F` | 全屏放映 |
| `Home` / `End` | 跳到首页 / 尾页 | `Ctrl + P` | 展开全部步骤导出 PDF |

---

## 目录结构

```text
web-slides/
├── SKILL.md                   # Antigravity Skill 规范与制作流程
├── templates/
│   ├── deck-template.html     # 零依赖单文件 16:9 演示引擎模板（可直接双击预览）
│   └── portal-template.html   # 多份课件汇总门户页模板
├── references/
│   └── components.md          # 版式原语、步进属性与 DECK_HOOKS 速查手册
├── scripts/
│   └── validate_deck.py       # 自动化校验脚本（结构/步进连续性/重复ID/JS语法/密度）
├── README.md
├── LICENSE
└── .gitignore
```

---

## 安装与使用

### 1. 作为 Antigravity Skill 安装

- **全局安装**（所有项目通用）：
  ```bash
  # macOS / Linux
  git clone https://github.com/TodayYoHoHo/web-slides.git ~/.gemini/config/skills/web-slides

  # Windows (PowerShell)
  git clone https://github.com/TodayYoHoHo/web-slides.git "$env:USERPROFILE\.gemini\config\skills\web-slides"
  ```
- **项目级安装**（仅当前仓库使用）：
  ```bash
  git clone https://github.com/TodayYoHoHo/web-slides.git .agents/skills/web-slides
  ```

安装后，在对话中直接要求 Agent：
> “用 `web-slides` 把这份文档做成交互网页 PPT”

Agent 会自动加载 `SKILL.md` 并基于模板生成单文件 HTML 演示文稿。

### 2. 直接体验或校验模板

- 双击打开 `templates/deck-template.html` 即可在浏览器中直接体验完整演示引擎（也可开启 GitHub Pages 在线展示）。
- 使用内置 Python 校验脚本检查任意生成的演示文稿：
  ```bash
  python scripts/validate_deck.py templates/deck-template.html
  ```

---

## 致谢

视觉与交互引擎设计灵感源自郭宇航老师课程网站 [ds.hltbit.top/2026](https://ds.hltbit.top/2026/) 的交互课件系统。

## License

[MIT](./LICENSE)
