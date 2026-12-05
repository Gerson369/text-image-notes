---
name: text-image-notes
description: 图文卡片 v1.7.0。制作白底、细无衬线、居中标题和细线分区的 3:4 小红书图文与实录视频卡片。支持纯文字、照片、AI 一体生图、AI 小插画＋HTML，以及把已有录屏或短片置于卡片中间并导出 MP4 与同版封面。
---

# 图文卡片｜白底细线模块 v1.7.0

调用时显示「图文卡片（v1.7.0）」，技术调用名保持 `$text-image-notes`。名称与版本提示仅在聊天中展示，不写入卡片画面。

把内容做成有留白、有阅读顺序的3:4图文卡片。HTML路线为1080 × 1440；第3项一体生图优先工具支持的原生3:4尺寸，记录实际像素，不为凑尺寸后期改图。页面顶部不加栏目小字、期号或版本号一排；保留整页左上矩形栏目签。标题居中，最多两行；下方主面板内部用浅灰细线分格。下方模块按信息关系组合，不能每页机械套同一张表。

## 制作流程

**实录视频卡片（第 5 种制作方式）**：用户给出视频并想要上方标题、中间实录、下方说明，或明确要带图文卡片版式的成片时，直接读 `references/embedded-video.md`。按镜头做文字与时间计划，运行 `scripts/render_video_card.py`，交付 1080 × 1440 MP4 和同版 PNG 封面。下面的分页流程用于静态图文。

1. 能推断就不问；按 `references/intake.md` 一轮确认必要的制作方式与强调色。列选项时固定为①纯文字排版（PNG＋可编辑HTML）②照片图文排版（PNG＋可编辑HTML）③AI图文一体生图（PNG＋文字稿和提示词，无可编辑HTML）④AI小插画＋HTML排版（PNG＋可编辑HTML＋插画素材）⑤实录视频卡片（MP4＋封面PNG），每项后说明制作与修改方式。已明确选择的不重复问；两种AI方式均采用细线小插画，按上下文区分一体生图或可编辑HTML。
2. 按 `references/content-planning.md` 把文章改成大白话，规划封面＋完整内页；按 `references/title-rules.md` 为封面选痛点、反差或具体收获钩子，让内页兑现标题；逐页选出需要标记的结论、动作或数据。超出容量就拆页，关键依据和限制不丢。
3. 读 `references/layout-skeleton.md` 与 `references/layout-recipes.md`：逐页决定标题、栏目签、主体、下方组合和留白理由。页脚按 `references/footer-branding.md`：优先用户自定义账号、头像或文字；未指定时用简短主题名，右侧为页码。
4. 读 `references/typography-rules.md`、`references/palettes.md`、`references/components.md`，锁定版式与文字。第1、2、4项HTML路线复制 `templates/magazine-card.html`，配置并交付本地字体；第3项把这些规则写入整页生图提示词，不另排文字。
5. 第3项读 `references/ai-line-illustrations.md`，逐页将文字、插画和版式一次生成整张卡片；第4项读 `references/ai-spot-html.md`，先生成独立细线小插画，再用HTML排真实可编辑文字、网格与插画。使用照片时按 `references/photo-subject-map.md` 检查主体与裁切。
6. HTML路线运行 `node scripts/check_card.mjs card.html --png card.png` 并修阻断项；第3项逐张核对成图文字、数字、比例、背景和视觉层级，错误通过生图工具重生成或编辑整页修复。各路线都看原图和360px缩略图，不能把HTML检查通过当作AI成图验证。
7. 多页默认附总览：`python scripts/compose_sheet.py <卡片目录> --out 总览.png`。总览保留每张卡的3:4比例，加细边框、卡间距和轻阴影；总览画布按页数扩展。
8. 第1、2、4项交付分目录的PNG与可编辑HTML、本地资产，第4项另附AI插画素材和提示词；第3项交付独立成品图、逐页文字稿、逐页提示词与生成记录，不虚称有可编辑文字层。可另附HTML看图页，但标明仅预览。各路线都附总览、发布文案与SOURCES.md；示意数字必须标明。
9. 需要把静态卡片交给后续动画制作时，读 `references/video-handoff.md` 并运行现有 `scripts/export_for_video.py`。总览放在单页目录之外，避免被当成视频卡片。

## 核心规范

- 画布3:4，HTML为1080 × 1440，第3项按工具原生尺寸同比例执行；正文安全边距≥64px，默认左右88、上下80。纯白背景。整页左上角矩形签贴齐画布(0,0)，仅此签内文字可进入页边区域，签内仍保留14px上下、24px左右留白。
- 全部无衬线细字体：标题300字重、正文300；重要短语与关键数据可500—600。靠字号建立标题层级，不能整页加粗。
- 标题居中、最多2行，每行≤9个汉字，语义断行；正文≥28px、导语≥30px、栏目签/来源/页码≥22px。放不下就删字、拆页或换结构。
- 整页左上角一个贴边矩形栏目签；主面板直角、浅灰细线，写真实栏目或类别。签不是按钮，不能遮住正文；单张卡片无投影、无渐变。轻阴影只用于多页总览的卡片外部。
- 同一套图选择克莱因蓝、橙色或暗红色之一；亮黄保留兼容。按 `references/emphasis.md` 为每页安排一个主要阅读重点，可用字号、留白、局部着色或一个重点底色格；不强制每页上色。`.emphasis`保留既有局部着色用法，`.key`用于重点色，`.num`用于数据；整格底色通常最多一格。
- 主体与下方模块根据内容选择：整块、双栏、三步、四格、四格＋右侧通栏。右侧通栏须有真实内容（结论、限制或下一步），不放虚假按钮或空箭头。
- AI小插画使用稀疏细线、自然手绘轮廓和少量本套强调色，辅助正文；在完整白底卡片中只占小区域。第3项与文字同次生成；第4项独立生成后放入HTML。两项不能混称，不为加图缩小正文。
- 留白来自页边、标题与面板间距、格内边距；少信息就合并格子，禁止为了填满而凑数据。通常每页一个主面板，内部1—5个有用分区。
- 卡面正文用普通人听得懂的大白话，术语随文解释，方法写成能照做的动作；封面有钩子，内页有答案，不编造效果或事实。示例和骨架教学图可标示意区。字体、事实、图片主体与来源仍需人工确认。

## 按需参考

风格与检查：`references/style-system.md`、`references/quality-checklist.md`、`references/failure-modes.md`。
题材与标题：`references/category-routing.md`、`references/title-rules.md`。
总览规范：`references/contact-sheet.md`。照片选择：`references/photo-selection-rules.md`。
AI整张一体生图：`references/ai-line-illustrations.md`。AI小插画＋HTML：`references/ai-spot-html.md`。重点层级：`references/emphasis.md`。
