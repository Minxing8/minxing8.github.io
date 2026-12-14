# minxing8.github.io

刘敏行的个人主页：<https://minxing8.github.io>

基于 [Jekyll](https://jekyllrb.com/) 和 [al-folio](https://github.com/alshedivat/al-folio) 主题。推送到 `main` 分支后，GitHub Actions 会自动构建并发布，大约 5 分钟后上线（进度见仓库的 **Actions** 页）。

---

## 内容都在哪里

日常要改的东西只在下面这些位置，其余文件是主题代码，一般不用碰。

| 网站上看到的 | 改这里 |
|---|---|
| 首页自我介绍、研究方向、Open to work 卡片、研究兴趣标签 | `_pages/about.md` |
| 首页头像 | `assets/img/profile/minxing.jpg` |
| **News**（首页的一句话动态） | `content/_news/` |
| **Posts**（会议、访学等带照片的帖子，首页 Latest posts 卡片） | `content/_updates/` |
| **Blog**（个人感想，不上首页） | `content/_posts/` |
| **Projects** | `content/_projects/` |
| **Publications**（论文列表，首页 Selected publications） | `content/_bibliography/papers.bib` |
| **CV 页面** | `_data/resume.json` |
| CV 的 PDF 下载 | `assets/pdf/`，文件名在 `_pages/cv.md` 的 `cv_pdf:` |
| 网站标题、邮箱、社交链接（GitHub、LinkedIn、Scholar…） | `_config.yml` 开头部分 |
| 页面样式（颜色、字体、动画） | `_sass/_modern.scss` |

图片统一放在 `assets/img/` 下，**每篇内容一个文件夹，文件夹名和内容文件名相同**：

```
assets/img/
├── profile/                         头像
├── posts/2026-03-10-wacv-2026-oral/  对应 content/_updates/2026-03-10-wacv-2026-oral.md
├── blog/2024-12-03-birthday-.../     对应 content/_posts/ 里同名文件
├── projects/uv-reid/                 对应 content/_projects/uv-reid.md
└── publication_preview/              论文缩略图（papers.bib 里的 preview 字段）
```

PDF（论文、CV）放在 `assets/pdf/`。

`materials/` 是做网页用的内部素材，已被 git 忽略，不会上传。要用到网页上的图片，用下面的脚本从 `materials/` 复制到 `assets/img/` 对应的文件夹。

---

## 新增内容

模板在 `templates/`，最省事的是用脚本自动生成（会填好日期、文件名，并建好图片文件夹）：

```bash
scripts/new.sh news    "Visiting ETH Zurich"
scripts/new.sh post    "Talk at ECCV 2027"          # 可加日期：... "Talk at ECCV 2027" 2027-09-30
scripts/new.sh blog    "Some thoughts on agents"
scripts/new.sh project "My new project"
```

标题用英文（用来生成文件名和网址），生成后打开文件改内容即可。

### 加照片

```bash
python3 scripts/add_images.py assets/img/posts/2027-09-30-talk-at-eccv-2027  materials/activities/eccv/*.HEIC
python3 scripts/add_images.py assets/img/posts/2027-09-30-talk-at-eccv-2027  materials/activities/eccv/IMG_1.HEIC --name cover
```

脚本会把照片转成 JPG、缩到长边 1600px、**去掉 GPS 等元数据**。iPhone 的 HEIC 需要先 `pip install pillow-heif`。

### 各类内容怎么写

**News**（`content/_news/YYYY-MM-DD-xxx.md`）—— 只要日期和一句话：

```markdown
---
date: 2027-01-08
---

Presented **UV-ReID** at **WACV 2027** in Orlando. [Read more]({{ '/posts/2027/wacv-2027/' | relative_url }})
```

首页显示最新 5 条（数量在 `_config.yml` 的 `announcements.limit`）。

**Post**（`content/_updates/`）—— 会议、访学等。`cover` 是卡片封面图，`permalink` 是网址。首页显示最新 3 篇。

**Blog**（`content/_posts/YYYY-MM-DD-xxx.md`）—— 随笔感想，只出现在 Blog 页。

**Project**（`content/_projects/xxx.md`）—— `category: published` 放在"Published work"，`category: experiments` 放在"Research experiments"；`importance` 越小越靠前；`img` 是卡片图。

**Publication** —— 把 `templates/publication.bib` 里的条目复制到 `content/_bibliography/papers.bib` **最上面**，填好字段：
- `selected = {true}` 会显示在首页；
- `preview` 是 `assets/img/publication_preview/` 里的缩略图；
- `pdf` 是 `assets/pdf/` 里的文件；
- 作者名后加 `*` 并写 `annotation = {* Equal contribution}` 表示共同一作。

**CV** —— 改 `_data/resume.json`（教育、经历、论文、项目、活动、技能等）。新 PDF 放进 `assets/pdf/`，再改 `_pages/cv.md` 的 `cv_pdf:`。

### 常用 Markdown

```markdown
**加粗**   _斜体_   [链接文字](https://...)
## 小标题
- 列表

{% include figure.liquid path="assets/img/posts/xxx/photo.jpg" class="img-fluid rounded" %}
<div class="caption">图片说明</div>
```

公式用 `$$ ... $$`。

---

## 发布

```bash
git add -A
git commit -m "Add post: Talk at ECCV 2027"
git push
```

几分钟后刷新网站即可。如果没变化，去 GitHub 仓库的 **Actions** 页看 "Deploy site" 是否成功，点进去可以看到出错的步骤。

GitHub Pages 的设置不用动：Actions 把网站构建到 `gh-pages` 分支，Pages 从那个分支发布。

---

## 仓库结构

```
content/            你写的内容（News / Posts / Blog / Projects / Publications）
_pages/             各页面的框架；about.md 是首页文字
_data/resume.json   CV 页面数据
assets/             图片、PDF、样式和脚本
templates/          新内容模板
scripts/            new.sh（新建内容）、add_images.py（加照片）
_config.yml         网站设置
_layouts/ _includes/ _sass/ _plugins/   主题代码
.github/workflows/  自动部署（deploy.yml）和格式检查
```

主题来自 [al-folio](https://github.com/alshedivat/al-folio)（MIT License，见 `LICENSE`）。
