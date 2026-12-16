# ARLM e.V. – Design System

arlmev.de 的设计规范。来源：现有 `css/site.css`、logo（`images/logo.png`）和插画 `images/hero.svg`。
新页面、新组件都按这里写；要偏离时先改这份文件，再改 CSS。

## 1. 原则

- **明亮、直接、像一块乐高积木**：大块纯色（黄 / 黑 / 白）分区，粗黑线条，圆角药丸按钮。不要渐变背景、玻璃拟态、阴影堆叠。
- **给家长看的，不是给投资人看的**：先回答"孩子能学什么、什么时候、在哪、怎么报名"。真实照片和日期比口号重要。
- **德中双语，同一套版式**：德文是主站（`/`），中文在 `/zh/`。两边结构一致，只换文字。
- **DSGVO 优先**：不加载外部字体、脚本、统计、嵌入播放器。图片、视频都放在本站。

## 2. 颜色

只有浅色模式（品牌黄在深色模式下不成立，不做 dark mode）。

| Token | 值 | 用途 |
|---|---|---|
| `--yellow` | `#ffe100` | 品牌主色。Hero、页头 `.pagehead`、捐款框、深色区块里的强调数字 |
| `--yellow-soft` | `#fff6b8` | 交替区块背景（`.wro`）、标签 `.tags li`、提示框 `.note` |
| `--ink` | `#161616` | 正文、标题、主按钮、粗线条；深色区块背景（facts / contact / footer） |
| `--muted` | `#555` | 次要文字、导语 `.intro`、图注 |
| `--blue` | `#1747c9` | 唯一的交互色：链接、焦点框、时间线高亮 |
| `--line` | `#e4e4e4` | 发丝分隔线（页头底线、列表分隔） |
| `--paper` | `#fff` | 页面底色 |

深色区块里：正文 `#ddd`/`#eee`，次要 `#bbb`，链接用 `--yellow`。

语义色（目前只在插画 / 少量状态里用，**不要**用作装饰）：

| 含义 | 值 | 备注 |
|---|---|---|
| success | `#2e7d32` | 5.1:1 on white |
| warning | `#8a5a00` | 5.9:1 on white（黄色本身是品牌色，不能当警告） |
| danger | `#c62828` | 5.6:1 on white |
| info | 用 `--blue` | |

对比度（WCAG AA 已核对）：ink/yellow 13.8:1，blue/white 7.6:1，blue/yellow-soft 6.9:1，muted/white 7.5:1，muted/yellow-soft 6.8:1，`#ddd`/ink 13.3:1。
**禁止**：黄字放白底、`--line` 色做文字、蓝色做大面积背景。

Logo 里的黄是偏柠檬的 `#f0ea5a`，网站用更饱和的 `#ffe100`。logo 只放在白底页头里，不要放在 `--yellow` 底上（两种黄会打架）。

## 3. 字体

系统字体栈，不加载 web font：

```
"Segoe UI", system-ui, -apple-system, Roboto, "Helvetica Neue", Arial,
"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif
```

代码 / IBAN：`ui-monospace, Consolas, monospace`。

| 角色 | 字号 | 行高 | 字重 |
|---|---|---|---|
| Display `h1` | `clamp(34px, 5vw, 54px)` | 1.1 | 800，字距 -0.01em |
| `h2` 区块标题 | `clamp(28px, 3.4vw, 40px)` | 1.1 | 800 |
| `h3` 卡片标题 | 20px | 1.1–1.25 | 700 |
| 大数字（facts / 年份） | `clamp(26px, 3vw, 36px)` / 28px | 1.1 | 800 |
| 导语 `.lead` / `.intro` | 18–21px | 1.6 | 400 |
| 正文 | 17px | 1.6 | 400 |
| 小字（标签、导航、页脚） | 15–16px | 1.5 | 400–600 |
| 图注 / 日期 | 14px | 1.4 | 400–700 |

中文页面正文行高可放到 1.75（`:lang(zh) body`）。标题不要全大写；德文长词靠 `hyphens: auto` 断行。

## 4. 间距与布局

4px 基数：`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96`。新代码只用这些值。

- 区块上下留白 `.band`：`clamp(48px, 7vw, 96px)`。
- 内容宽度 `--max: 1160px`；左右内边距 `max(20px, 4vw)`。
- 正文长文（Satzung、Impressum）最多 760px（`.doc`）。导语最多 40em。
- 网格间距：卡片 36–48px，紧凑列表 12–24px。
- 断点（max-width）：**860px**（Hero、时间线变单列）、**760px**（导航换行、多列变单列）、**700px**（卡片网格单列）。手机优先检查 375px。

区块节奏：白 → `--yellow-soft` → 白 → … ；`--ink` 深色区块只用于 facts 条、联系方式和页脚。不要连续两个同色区块。

## 5. 形状与层次

- 圆角：`999px` 药丸（按钮、语言切换、日期徽章）；`10px` 面板（捐款框、提示框、媒体卡片）；`6px` 标签。照片本身可用 10px 圆角。
- 边框：`1px var(--line)` 发丝线做分隔；`3px var(--ink)` 顶线标出卡片；`4px var(--ink)` 时间线。
- **不用阴影**。层次靠色块和粗线，不靠投影。唯一例外：时间线高亮点的双圈 `box-shadow`。

## 6. 组件

**按钮** `.btn`：48px 高，药丸，700 字重。
- primary：`--ink` 底白字；secondary `.btn.alt`：透明底 + 2px ink 边框。
- 在深色区块里反过来用：`--yellow` 底 ink 字。
- hover：加下划线（不变色）；focus：`3px solid var(--blue)` 外框，偏移 2px；disabled：不使用——没有可提交的表单。
- 不做 danger 按钮：网站没有破坏性操作。

**导航** `.top`：白底粘顶，底部发丝线，logo 44px 高。链接 ink 色 600 字重，hover 下划线；当前页 `aria-current="page"`、首页当前区块 `.here` 加 2px 下划线。语言切换是带 2px 边框的药丸。
760px 以下（有 JS 时）：60px 高的粘顶条 = logo 36px + 语言药丸 + 44×44 汉堡按钮（三条 3px 粗线，打开时变 ×）；菜单从条下展开，19px 大字、每行约 50px、底部 4px ink 粗线。没有 JS 时退回到换行显示的全部链接。

**卡片**（`.grid article`）：无背景、无边框，只有 3px ink 顶线 + 18px 上内边距。标签 `.tags` 用 `--yellow-soft` 小块。

**媒体卡片**（活动回顾用）：照片 / 视频在上（10px 圆角，固定比例 4:3 或 3:4，`object-fit: cover`），下面是日期徽章 + `h3` + 一两段文字。视频用原生 `<video controls preload="none" poster>`，不自动播放、不嵌入第三方播放器。图片必须写 `width`/`height` 和 `loading="lazy"`。海报类图片（带大段中文的宣传图）只在中文页或没有照片时用。

**日期徽章**：药丸，ink 底黄字，14px 700，例如 `25.04.2026`（德）/ `2026年4月25日`（中）。

**时间线** `.steps`：4 列，4px ink 顶线，20px 圆点；高亮年份用蓝点 + 蓝字。860px 以下改竖排左侧线。

**面板** `.bank` / `.note`：10px 圆角，14px 18px 内边距；捐款用 `--yellow`，说明用 `--yellow-soft`。

**图片查看器**（Aktuelles）：点照片在本页打开，深色底（ink 96%），黄色圆形按钮（关闭 / 上一张 / 下一张，48px）。键盘 ← → Esc，手机左右滑动。图注 = 帖子标题 + alt + 序号。Ctrl/⌘-点击仍可在新标签打开原图。

**章程目录**（`.toc`）：手机上是一排 § 按钮；≥1100px 变成右侧粘性目录（4px ink 左线，带标题），当前 § 黄底高亮。

**表格**（Satzung 等以后需要时）：无竖线；表头 700 字重 + 2px ink 底线，行之间 1px `--line`；数字右对齐。

**表单 / 对话框 / toast**：目前不做。报名走 `mailto:`，这样不需要处理个人数据。真要加表单时：输入框 48px 高、2px ink 边框、10px 圆角，错误用 danger 色文字 + 图标，不只靠颜色。

## 7. 动效

几乎没有。hover 只改下划线，不做位移、缩放、视差、滚动动画。若需要过渡：`150ms ease-out`，只动颜色/透明度；包在 `@media (prefers-reduced-motion: no-preference)` 里。视频不自动播放。

## 8. JavaScript

只有一个自写文件 `js/site.js`（`defer`），做渐进增强：手机菜单、首页/章程的当前位置高亮、图片查看器。原则：
- 不用框架、不加载外部脚本、不写 cookie / localStorage、不做统计。
- 关掉 JS 页面必须照样能用（链接都是真链接，图片链接指向原图）。
- JS 生成的按钮都有 `aria-label`（德/中按页面语言），菜单有 `aria-expanded`，Esc 可关闭。
- 例外：`index.html` 的 `<head>` 里有一段内联的语言跳转（浏览器首选中文 → `zh/`；`?lang=de` 或从本站页面过来时不跳）。GitHub Pages 不认 `.htaccess`，所以用它代替那条服务器规则。

## 9. 图片与内容

- 照片来自协会小红书账号；上传前压缩到长边 ≤ 1200px、JPEG 质量约 80，去掉 EXIF（含 GPS）。
- 有孩子正脸的照片：只用家长已同意公开的（DSGVO / KUG）；拿不准就选背影、手部、作品或模糊处理过的图。
- 文件名用 `年份-主题.jpg`，放 `images/aktuelles/`；视频放 `media/`，每段 ≤ 5 MB。
- 每张图写有意义的 `alt`（德文页德文、中文页中文）；纯装饰图 `alt=""`。

## 10. Do / Don't

Do
- 用 `--yellow` / `--ink` 大色块分区，用粗黑线做结构。
- 先放日期、地点、年龄、价格这些家长真正要找的信息。
- 新颜色、新字号先加到 `:root` 变量里，再用。

Don't
- 紫蓝渐变、霓虹光晕、玻璃卡片、彩色投影——典型"AI 生成站"的样子。
- emoji 当图标、满屏 icon 网格、"🚀 赋能未来"式口号。
- 引入 Google Fonts、CDN 脚本、YouTube/Instagram 嵌入、cookie 横幅（不需要就别造）。
- 把小红书海报原样当正文——要把信息抽出来写成文字，海报只当配图。
