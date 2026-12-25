# Web Slides 版式原语与组件速查手册

## 1. 幻灯片容器与属性

每一页为一个 `<section class="slide">`：

```html
<section class="slide" data-section="章节名" data-title="本页标题" data-notes="演讲者备注内容" data-hook="可选JS钩子名">
  <div class="slide-body">
    <p class="slide-kicker">01 · KICKER</p>
    <h1 class="slide-title">本页标题</h1>
    <!-- 内容区 -->
  </div>
</section>
```

- 引擎会自动为每页补全顶部 `.slide-header`（演示总标题 + `data-section`）和底部 `.slide-footer`（`data-title` + 页码 `01 / 10`）。
- 封面页使用 `class="slide slide-cover"`，章节过渡页使用 `class="slide slide-section"`。

---

## 2. 步进状态机属性（2D: page, step）

| 属性 | 行为 | 适用场景 |
| :--- | :--- | :--- |
| `data-step="k"` | 当 `step >= k` 时显示；未到时保持 `visibility: hidden` 占位不跳动 | 逐条要点、卡片依次出现、问答气泡 |
| `data-step-only="k"` | **仅**当 `step === k` 时显示，其余步骤 `display: none` | 同一位置切换不同算法状态图帧 |
| `data-step-active="k"` | 当 `step === k` 时添加 `.is-active` 类 | 代码逐行高亮（`.code-line`）、表格行高亮（`tr`） |

**规则**：同一页内出现的步进编号必须从 `1` 开始连续递增（如 `1, 2, 3`），不可跳号（如 `1, 3`）。

---

## 3. 版式与组件类

- **多栏布局**：
  - `.layout-2col`：等宽双栏
  - `.layout-split-60-40`：左 60% 右 40%（适合左代码/大图 + 右说明/公式）
  - `.layout-3col`：等宽三栏
  - `.card-grid`：自适应卡片网格
- **卡片**：`.card`（可选修饰 `.card-accent`、`.card-orange`、`.card-blue`、`.card-featured` 焦点卡、`.card-badge` 编号徽章）
  - **配色克制原则**：同一组卡片应保持统一的主题主色与白底 `.card`，避免红/蓝/绿/橙混色拼接；仅用 1 张 `.card-featured` 或 `.callout-think` 作为视觉焦点。
- **提示条**：
  - `.callout-think`：自动带橙色前缀 `"想一想　"`
  - `.callout-note`：蓝色提示卡
  - `.callout-tip`：绿色提示卡
- **师生问答气泡**：
  ```html
  <div class="dialogue">
    <p class="ask" data-step="1"><b>问</b>问题内容？</p>
    <p class="answer" data-step="2"><b>答</b>解答内容。</p>
  </div>
  ```
- **代码逐行高亮**：
  ```html
  <pre class="code-block"><span class="code-line" data-step-active="1">line 1</span>
  <span class="code-line" data-step-active="2">line 2</span></pre>
  ```
- **公式卡**：`<div class="formula-card">T(N) = O(N log N)</div>`
- **数据表格**：`<table class="data-table">...</table>`（高亮行可加 `class="row-hot"` 或 `data-step-active="k"`）
- **SVG 舞台**：`<div class="svg-stage"><svg viewBox="0 0 800 340">...</svg></div>`

---

## 4. 自定义互动实验（`DECK_HOOKS`）

在 `<section class="slide" data-hook="myLab">` 中绑定自定义交互逻辑，并在 `/* HOOKS_START */ ... /* HOOKS_END */` 之间注册：

```js
window.DECK_HOOKS.myLab = (step, slideEl) => {
  // 根据当前 step 或页面内 slider/button 更新 DOM / SVG
};
```

注意：交互控件（`<input>`、`<button>`、`<select>`）的点击不会触发翻页（引擎已过滤 `e.target.closest("button, a, input, select, textarea, label")`）。

---

## 5. 内置 4 套主题（`data-theme`）

- `editorial-pine`（默认）：宣纸 `#fafbf7` + 深松绿 `#19382f` + 暖橙 `#df6035` + 典雅金 `#c8963e`
- `academic-navy`：冷白 `#f8fafc` + 学院深蓝 `#10213d`
- `minimal-ink`：纯白 `#ffffff` + 极简黑 `#18181b`
- `dark-slate`：深夜蓝 `#0f172a` + 浅灰白 `#f1f5f9`
