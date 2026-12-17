# Jiaxiang Xue — personal website

Four pages: About, Projects, Contact, and CV. The website uses a pale peach-pink background and warm rose accents.

## 修改文字

日常修改只需要编辑 **site.json**，不用修改 HTML、CSS 或 Python。

| 想修改什么 | site.json 中的位置 |
| --- | --- |
| 首页三段个人介绍 | `about` 数组 |
| 首页公告与机会信息 | `news` 数组中的 `label` 和 `text` |
| 项目标题、年份、领域和介绍 | `projects` 数组 |
| Contact 页说明 | `contact` 数组 |
| 姓名、身份、邮箱、LinkedIn、所在地 | `profile` 对象 |
| CV 页的说明文字 | `cv_description` |

操作步骤：

1. 登录 GitHub，进入网站仓库。
2. 打开 `site.json`，点右上角铅笔图标（Edit this file）。
3. 只修改对应双引号里面的文字。
4. 点击 **Commit changes…**，填写简短说明，例如 `Update my introduction`。
5. 选择保存到 `main`，再点击 **Commit changes**。
6. 打开仓库顶部 **Actions**，等待 `Publish personal website` 显示绿色成功。再打开网站，刷新查看。

JSON 是有格式要求的：保留双引号、逗号和括号；文字中需要双引号时写成 `\"`。可以用 `**文字**` 表示加粗。每段介绍是数组里独立的一项。想分两段项目介绍，可以在 `description` 字符串中用 `\n\n`。

如果只想更改一句介绍，找到它并替换这句英文即可。不要把整段文字贴到浏览器地址栏，也不用编辑生成后的网页文件。

首页介绍和项目介绍支持链接，写法是 `[显示的名字](https://网址)`。例如 `[Matthew Engelhard](https://engelhard-lab.github.io/)`。网页会显示可点击的名字，并在新标签页打开。News 公告保持纯文字。

## 更新 News

例如把一条公告修改为：

```json
{
  "label": "January 2027",
  "text": "I am looking for summer 2027 research internships in machine learning and health AI."
}
```

一条公告对应 `news` 数组中的一个对象。可以修改现有条目、添加条目或删除过期条目。

## 补充项目

两个项目的 `description` 目前为空。后续直接在双引号内填入你确认好的英文介绍。标题、年份和方向也可修改。不要在未核实前加入效果数字或成果。

## 换简历和照片

- 简历：把新 PDF 重命名为 `Jiaxiang_Xue_CV.pdf`，在仓库里通过 **Add file → Upload files** 上传到根目录，替换同名文件并提交。
- 照片：上传新的 `jiaxiang-lakeside.jpg` 替换同名文件。
- 照片下方说明：修改 `profile.photo_caption`。

每次提交后都由 Actions 自动重新生成并发布，不需要再手动点发布。GitHub Pages 必须先在仓库 **Settings → Pages → Build and deployment → Source** 中选择 **GitHub Actions**。

## 如果改错了

如果 JSON 格式错误，Actions 会变红，新的版本不会部署。先检查刚改动处的引号和逗号；网站会继续显示上一次成功部署的版本。也可以在文件的 **History** 中查看并复制上一版文字，然后重新提交。

## 本机修改（可选）

在这个目录运行：

```bash
python3 build_pages.py
```

生成的 `_site/` 是四页网站，`preview.html` 是可单独打开的预览。只发布网页可运行 `python3 build_pages.py --no-preview`。脚本仅用 Python 标准库，没有额外依赖。

## 发布状态

仓库地址：https://github.com/LeslieXue/LeslieXue.github.io

网站地址（部署成功后）：https://lesliexue.github.io/

直接编辑文字：https://github.com/LeslieXue/LeslieXue.github.io/edit/main/site.json

查看发布进度：https://github.com/LeslieXue/LeslieXue.github.io/actions

首次发布或更新是否成功，以 Actions 中的绿色完成状态为准。

官方文档：[GitHub 网页编辑文件](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files)；[GitHub Pages 自定义工作流](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。
