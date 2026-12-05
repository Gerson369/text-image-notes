# 图文卡片

**图文排版 · 实录视频**

**把笔记、照片和录屏排成可以直接发布的 3:4 图文与视频卡片。**

一个面向 Codex 的开源 Skill。默认采用白底细线网格风：居中大标题、细无衬线字体、浅灰分格和充分留白，用少量蓝色突出关键数据。每页 1080 × 1440，3:4 比例。

当前版本 **v1.7.0** · 调用名 `$text-image-notes` · [项目官网](https://guoxinseed.com/projects/text-image-notes/) · [下载 v1.7.0](https://github.com/Gerson369/text-image-notes/releases/tag/v1.7.0) · [MIT 许可](LICENSE)

## 单页案例

下面展示的都是已经生成、可以直接发布的独立 PNG。单页每行 3 张，点击图片查看原图；每套完整 9 张也保留在对应目录中。

### 卡片盒笔记法

把人物案例、笔记原则与具体操作拆成连续卡片。用细线关系图讲清卡片如何连接，用短句说明每一步怎么做。

<table>
<tr>
<td width="33%" align="center"><a href="docs/examples/zettelkasten/png/01_封面.png"><img src="docs/examples/zettelkasten/png/01_封面.png" alt="封面：让笔记长成文章" width="320"></a><br>封面：让笔记长成文章</td>
<td width="33%" align="center"><a href="docs/examples/zettelkasten/png/04_固定地址.png"><img src="docs/examples/zettelkasten/png/04_固定地址.png" alt="内容页：给卡片地址，也给想法连线" width="320"></a><br>内容页：给卡片地址，也给想法连线</td>
<td width="33%" align="center"><a href="docs/examples/zettelkasten/png/07_解释链接.png"><img src="docs/examples/zettelkasten/png/07_解释链接.png" alt="操作页：把链接的理由写清楚" width="320"></a><br>操作页：把链接的理由写清楚</td>
</tr>
</table>

[查看完整 9 张单页](docs/examples/zettelkasten/png) · [研究出处与编辑说明](docs/examples/zettelkasten/SOURCES.md)

### 心理预演

从钢琴实验讲到实际使用方法，把实验发现、适用边界和行动步骤分别说清楚。数字只在需要时突出，不铺整格大色块。

<table>
<tr>
<td width="33%" align="center"><a href="docs/examples/mental-practice/png/01_封面.png"><img src="docs/examples/mental-practice/png/01_封面.png" alt="封面：不动手，也能练琴？" width="320"></a><br>封面：不动手，也能练琴？</td>
<td width="33%" align="center"><a href="docs/examples/mental-practice/png/02_钢琴实验.png"><img src="docs/examples/mental-practice/png/02_钢琴实验.png" alt="证据页：五天练习，两种方式" width="320"></a><br>证据页：五天练习，两种方式</td>
<td width="33%" align="center"><a href="docs/examples/mental-practice/png/07_短练查卡点.png"><img src="docs/examples/mental-practice/png/07_短练查卡点.png" alt="步骤页：短时间过流程，卡壳处做标记" width="320"></a><br>步骤页：短时间过流程，卡壳处做标记</td>
</tr>
</table>

[查看完整 9 张单页](docs/examples/mental-practice/png) · [研究出处与编辑说明](docs/examples/mental-practice/SOURCES.md)

## 整套总览

拼图每行 2 张。总览保留每张卡片的完整比例，卡片之间有间距、细边框和轻阴影。

<table>
<tr>
<td width="50%" align="center"><a href="docs/examples/zettelkasten/overview.png"><img src="docs/examples/zettelkasten/overview.png" alt="卡片盒笔记法：9张完整总览" width="480"></a><br>卡片盒笔记法 · 9 张</td>
<td width="50%" align="center"><a href="docs/examples/mental-practice/overview.png"><img src="docs/examples/mental-practice/overview.png" alt="心理预演：9张完整总览" width="480"></a><br>心理预演 · 9 张</td>
</tr>
</table>

## 能做什么

- 将长文重组为封面＋完整内容页，保留关键依据和限制条件。
- 封面用具体痛点、反差或收获吸引读者，内页给出答案；正文改成大白话，重点短语、结论和数据用加粗与强调色标记。
- 根据内容选择双栏、四格、步骤或右侧通栏，不机械复制相同布局。
- 标题居中、最多两行；整页左上角保留贴边矩形栏目签。
- 使用白底、细字体、浅灰边线与局部数据强调。
- 页脚左侧默认简短主题名，支持自定义账号名、头像或文字，也可留空；右侧保留页码，不自动添加来源与编辑说明。
- 交付独立 PNG、可编辑 HTML、本地字体、来源说明和发布文案。
- 检查文字越界、字号、字体加载、模块结构与栏目签位置，再生成完整总览。

适合知识分享、文章拆页、读书笔记、方法教程、学习卡片与小红书图文。可选纯文字排版、照片图文排版、AI图文一体生图、AI小插画＋HTML排版；列选项时说明交付文件和编辑范围，已有选择不重复确认。

已有录屏、演示或短片时，可以用**实录视频卡片**：上方居中标题，中间保持画面比例，下方放说明或搜索提示，直接导出 3:4 MP4 与同版 PNG 封面。见[实录视频卡片制作说明](references/embedded-video.md)。

## 安装与使用

### 安装到 Codex

从 [Releases](https://github.com/Gerson369/text-image-notes/releases/latest) 获取对应版本的 ZIP，或使用已有的本地压缩包。解压后将整个 `text-image-notes` 文件夹放入 Codex 的技能目录 `~/.codex/skills/`。安装后显示为 **图文卡片 · v1.7.0**。

也可以通过 Git 安装：

```bash
git clone https://github.com/Gerson369/text-image-notes.git ~/.codex/skills/text-image-notes
```

已存在同名文件夹时，请先备份，避免覆盖自己的改动。

### 调用示例

```text
$text-image-notes

把下面的文章做成一套完整的 3:4 图文卡片，包含封面和内容页。
使用白底细线网格风、纯文字与细线关系图。
PNG 图片和 HTML 源文件分开放，并附整套总览。

【在这里粘贴文章】
```

Skill 负责指导支持技能的 AI 助手理解内容、分页、排版与调用脚本；仅下载本仓库不会自动生成图片。无需图片生成 API 即可使用文字与细线模块完成出图。

页脚可在调用时直接说明，例如「左下角放我的账号 @账号名，使用我附上的头像」，也可指定一段文字或要求留空。没有提供署名时，会从内容提炼「成长与选择」「学习方法」等简短主题名。详见[页脚自定义规则](references/footer-branding.md)。

## 本地渲染

需要 Python 3.10+、Node.js 18+、Pillow、Playwright 与 Chromium。以下命令在仓库根目录执行：

```bash
python -m pip install Pillow
npm install --no-save playwright
npx playwright install chromium

node scripts/check_card.mjs examples/02_双栏对比.html --png card.png
python scripts/compose_sheet.py docs/examples/mental-practice/png --out overview.png
python scripts/quick_validate.py
```

已有 Playwright 或浏览器时，可通过 `PLAYWRIGHT_MODULE` 指定模块绝对入口，通过 `CHROMIUM_PATH` 指定浏览器。HTML 通过相对路径加载 `assets/NotoSansSC-VF.ttf`，复制页面时请一起保留字体与授权文件。

## 选择制作方式

选项后会直接注明制作与交付差异，编号保持一致：

| 选项 | 制作方式 | 交付与修改 |
| --- | --- | --- |
| 1. 纯文字排版 | 文字、重点标记与细线分格，无配图 | PNG＋可编辑HTML，可直接改字和版式 |
| 2. 照片图文排版 | 用户照片或图库照片与文字排版 | PNG＋可编辑HTML，可改字、换图和调整布局 |
| 3. AI图文一体生图 | 文字、细线小插画与版式同次生成整张图 | PNG＋文字稿和提示词；无可编辑HTML，改字需生图编辑或重生成 |
| 4. AI小插画＋HTML排版 | 先AI画独立小插画，再用HTML排文字与布局 | PNG＋可编辑HTML＋插画素材；可改字、调布局和换图，插画细节需生图编辑 |

四种方式都附总览、来源与发布文案。第3项可另附HTML看图页，但它不包含可直接修改的文字层。[完整选项说明](references/intake.md)。

## HTML路线交付目录示例

```text
文章标题/
├── PNG图片/          # 每张单页 PNG，同编号对应 HTML
├── HTML源文件/       # 可编辑页面，使用 ../assets/ 相对路径
├── assets/           # 本地字体、许可及需要的图片
├── 总览.png
├── SOURCES.md
└── 发布文案.txt
```

第3项一体生图交付成品PNG、逐页文字稿、提示词、生成记录、总览、来源和发布文案；不交付或承诺可编辑HTML源文件。

## 项目结构

| 目录或文件 | 用途 |
| --- | --- |
| `SKILL.md` | 技能入口与制作规范 |
| `agents/openai.yaml` | 中文显示名、版本和默认调用提示 |
| `references/` | 内容、布局、字体、照片与检查规则 |
| `templates/` | 可复用 HTML 模板与提示模板 |
| `scripts/` | 页面检查、PNG 渲染、总览与可选视频交接 |
| `examples/` | 五种可编辑布局样张 |
| `docs/examples/` | 两套真实案例，共 18 张单页及 2 张总览 |
| `assets/` | 本地字体与 OFL 许可 |

需要视频交接时再使用 `scripts/export_for_video.py`，详见 [交接说明](references/video-handoff.md)。静态图片渲染与外部视频播放器属于不同流程；外部视频效果需另行验证。

## 许可

项目代码与自制排版示例采用 [MIT License](LICENSE)。字体采用 [SIL OFL 1.1](assets/OFL.txt)，详见 [NOTICE.md](NOTICE.md)。案例中的论文与资料保留各自来源及权利归属。

## AI细线小插画，一体生图

第3项每次生成一张完整卡片：标题、正文、细线插画、网格与页脚一起生成。每页单独输出，不先做插画素材、不后期叠字合成；附逐页文字稿与提示词。[执行规范](references/ai-line-illustrations.md)。照片及纯文字的HTML路线继续可用。

## AI小插画＋HTML排版

第4项先生成独立细线小插画，再用HTML排标题、正文、分格与插画。交付PNG、可编辑HTML、本地字体、插画素材及提示词，可改字、调布局和换图；插画本身仍是PNG，画面细节需生图编辑。[执行规范](references/ai-spot-html.md)。
