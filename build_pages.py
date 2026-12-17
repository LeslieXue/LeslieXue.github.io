"""Generate the four static pages and a self-contained, paginated review copy."""
from pathlib import Path
from html import escape
from base64 import b64encode
import re
import json
import shutil
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
DIST = ROOT / '_site'
DIST.mkdir(exist_ok=True)
PREVIEW = ROOT / 'preview.html'
SITE = json.loads((ROOT / 'site.json').read_text(encoding='utf-8'))
PROFILE = SITE['profile']
for filename in ['styles.css', 'script.js', 'Jiaxiang_Xue_CV.pdf', 'jiaxiang-lakeside.jpg', 'favicon.svg']:
    shutil.copy2(ROOT / filename, DIST / filename)
LINKEDIN = PROFILE['linkedin']
if urlparse(LINKEDIN).scheme != 'https':
    raise ValueError('The LinkedIn link must start with https://')
CV = 'Jiaxiang_Xue_CV.pdf'
PAGES = [('about', 'index.html', 'About'), ('projects', 'projects.html', 'Projects'), ('contact', 'contact.html', 'Contact'), ('cv', 'cv.html', 'CV')]

def nav(active):
    return '<nav aria-label="Main navigation">' + ''.join(
        f'<a href="{file}" data-route="{key}"' + (' aria-current="page"' if key == active else '') + f'>{label}</a>'
        for key, file, label in PAGES) + '</nav>'

def header(active):
    return '<a class="skip-link" href="#main">Skip to content</a><header class="site-header"><a class="wordmark" href="index.html">Jiaxiang Xue</a>' + nav(active) + '</header>'

FOOTER = '<footer class="site-footer"><p>Jiaxiang (Leslie) Xue</p><p>Durham, NC · <span data-year>2026</span></p></footer>'
NEWS = '''<article class="news-item"><p class="news-date">Currently</p><p class="news-text">I am looking for research collaborations and summer 2027 internship opportunities in machine learning, data science, and health AI.</p></article>
<article class="news-item"><p class="news-date">Fall 2028</p><p class="news-text">I plan to pursue a PhD beginning in Fall 2028 and welcome conversations with researchers working in related areas.</p></article>'''

ABOUT = f'''<section class="about-intro" aria-labelledby="about-name">
<div class="about-copy">
  <div class="about-title"><h1 id="about-name">Jiaxiang <span class="nickname">(Leslie)</span> Xue</h1><p class="identity"><strong>Master of Biostatistics</strong> · Duke University</p></div>
  <div class="bio">
    <p>I am a master’s student in Biostatistics at Duke University, interested in <strong>machine learning, language models, and AI for healthcare</strong>.</p>
    <p>My research interests center on <strong>reliable and interpretable machine learning</strong>: understanding how models learn, which information they rely on, and how their behavior changes across settings. I am especially interested in language models and learning from health data.</p>
    <p>I received my B.S. in Information and Computing Science from Shanghai University in 2026. My background combines mathematics, statistical modeling, and programming, with experience in algorithm development, signal processing, and applied data analysis.</p>
  </div>
  <div class="profile-links" aria-label="Profile links"><a href="mailto:leslie.xue@duke.edu">Email</a><a href="cv.html">CV</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn<span class="sr-only"> (opens in a new tab)</span></a></div>
</div>
<figure class="portrait"><div class="portrait-frame"><img src="jiaxiang-lakeside.jpg" width="2400" height="1800" alt="Jiaxiang standing by a lakeside, with the Chicago skyline in the distance." fetchpriority="high"></div><figcaption>By the lake, Chicago · 2026</figcaption></figure>
</section>
<aside class="news" aria-labelledby="news-title"><h2 id="news-title">News &amp; opportunities</h2><div class="news-items" data-news>{NEWS}</div></aside>'''

PROJECTS = '''<header class="page-heading"><h1>Projects</h1><p>Selected work in signal processing and multimodal performance analysis.</p></header>
<div class="project-list">
<article class="project" aria-labelledby="pitch-title"><p class="project-meta">2025</p><div><h2 id="pitch-title">Voice Audio Pitch Recognition Algorithm Optimization</h2><p class="project-topic">Signal processing · Algorithm development</p><!-- Description intentionally left blank pending discussion. --><div class="project-description"></div></div></article>
<article class="project" aria-labelledby="freediving-title"><p class="project-meta">2026</p><div><h2 id="freediving-title">Multimodal Freediving Performance Analysis &amp; Optimization</h2><p class="project-topic">Multimodal data · Performance analysis</p><!-- Description intentionally left blank pending discussion. --><div class="project-description"></div></div></article>
</div>'''

CONTACT = f'''<div class="contact-layout"><section class="contact-intro" aria-labelledby="contact-title"><h1 id="contact-title">Contact</h1><p>I welcome conversations about research collaborations, summer internships, and shared interests in machine learning and healthcare AI.</p><p>Email is the best way to reach me. You can also connect with me on LinkedIn.</p><p class="contact-note">I am based in Durham, North Carolina, and plan to pursue doctoral study beginning in Fall 2028.</p></section>
<dl class="contact-details"><div><dt>Email</dt><dd><a href="mailto:leslie.xue@duke.edu">leslie.xue@duke.edu</a></dd></div><div><dt>LinkedIn</dt><dd><a href="{LINKEDIN}" target="_blank" rel="noopener">Jiaxiang (Leslie) Xue<span class="sr-only"> (opens in a new tab)</span></a></dd></div><div><dt>Affiliation</dt><dd>Master of Biostatistics<br>Duke University</dd></div><div><dt>Curriculum vitae</dt><dd><a href="cv.html">View my CV</a></dd></div></dl></div>'''

CV_PAGE = f'''<header class="cv-heading"><div><h1>Curriculum vitae</h1><p>Education, research, internships, and selected experience.</p></div><a class="button" href="{CV}" download="Jiaxiang_Xue_CV.pdf">Download CV (PDF)</a></header>
<object class="cv-viewer" data="{CV}" type="application/pdf" aria-label="Jiaxiang Xue’s curriculum vitae"><div class="cv-fallback"><p>Your browser cannot display this PDF inline.</p><p><a href="{CV}" download="Jiaxiang_Xue_CV.pdf">Download the CV</a> to read it.</p></div></object>
<p class="cv-help">If the document does not appear, use the download button above.</p>'''

def rich(text):
    """Render plain text, **bold**, and [label](http(s)://...) safely."""
    text = str(text)
    pattern = r'\[([^\]\n]+)\]\((https?://[^\s<>"()]+)\)|\*\*([^*\n]+)\*\*'
    parts, previous_end = [], 0
    for match in re.finditer(pattern, text):
        parts.append(escape(text[previous_end:match.start()]))
        if match[1] is not None:
            parts.append('<a href="' + escape(match[2], quote=True) + '" target="_blank" rel="noopener noreferrer">' + escape(match[1]) + '</a>')
        else:
            parts.append('<strong>' + escape(match[3]) + '</strong>')
        previous_end = match.end()
    parts.append(escape(text[previous_end:]))
    return ''.join(parts)

def paragraphs(items):
    return ''.join('<p>' + rich(item) + '</p>' for item in items)

news_html = ''.join('<article class="news-item"><p class="news-date">' + escape(item['label']) + '</p><p class="news-text">' + rich(item['text']) + '</p></article>' for item in SITE['news'])
ABOUT = ABOUT.replace(NEWS, news_html)
ABOUT = re.sub(r'(<div class="bio">).*?(</div>)', lambda m: m[1] + paragraphs(SITE['about']) + m[2], ABOUT, count=1, flags=re.S)
PROJECTS = '<header class="page-heading"><h1>Projects</h1><p>' + escape(SITE['projects_intro']) + '</p></header><div class="project-list">'
for number, project in enumerate(SITE['projects']):
    title_id = 'project-title-' + str(number)
    PROJECTS += '<article class="project" aria-labelledby="' + title_id + '"><p class="project-meta">' + escape(project['year']) + '</p><div><h2 id="' + title_id + '">' + escape(project['title']) + '</h2><p class="project-topic">' + escape(project['topic']) + '</p><div class="project-description">'
    if project['description'].strip():
        PROJECTS += paragraphs(project['description'].split('\n\n'))
    PROJECTS += '</div></div></article>'
PROJECTS += '</div>'
CONTACT = re.sub(r'(<h1 id="contact-title">Contact</h1>).*?(</section>)', lambda m: m[1] + paragraphs(SITE['contact']) + m[2], CONTACT, count=1, flags=re.S)
CV_PAGE = CV_PAGE.replace('Education, research, internships, and selected experience.', escape(SITE['cv_description']))
CONTENTS = dict(about=ABOUT, projects=PROJECTS, contact=CONTACT, cv=CV_PAGE)

# Profile fields are escaped before substitution. Paragraphs support bold and links.
full_name = ' '.join([PROFILE['first_name'], PROFILE['last_name']])
for key in CONTENTS:
    text = CONTENTS[key]
    text = text.replace('Jiaxiang <span class="nickname">(Leslie)</span> Xue', escape(PROFILE['first_name']) + ' <span class="nickname">(' + escape(PROFILE['preferred_name']) + ')</span> ' + escape(PROFILE['last_name']))
    for previous, value in [('leslie.xue@duke.edu', PROFILE['email']), ('Master of Biostatistics', PROFILE['degree']), ('Duke University', PROFILE['university']), ('By the lake, Chicago · 2026', PROFILE['photo_caption'])]:
        text = text.replace(previous, escape(value, quote=True))
    CONTENTS[key] = text
FOOTER = '<footer class="site-footer"><p>' + escape(PROFILE['first_name'] + ' (' + PROFILE['preferred_name'] + ') ' + PROFILE['last_name']) + '</p><p>' + escape(PROFILE['location']) + ' · <span data-year>2026</span></p></footer>'
(DIST / 'content.js').write_text('window.SITE_CONTENT = ' + json.dumps({'news': SITE['news']}, ensure_ascii=False).replace('<', '\\u003c') + ';\n', encoding='utf-8')

def head(title):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Jiaxiang (Leslie) Xue, Duke Master of Biostatistics student. Research interests in machine learning, language models, and healthcare AI."><meta name="theme-color" content="#fdf5f2"><title>{escape(title)} · Jiaxiang Xue</title><link rel="icon" type="image/svg+xml" href="favicon.svg"><link rel="stylesheet" href="styles.css"></head>'''

for key, file, label in PAGES:
    document = head(label) + f'<body data-page="{key}">' + header(key) + '<main class="page" id="main">' + CONTENTS[key] + '</main>' + FOOTER + '<script src="content.js"></script><script src="script.js"></script></body></html>\n'
    (DIST / file).write_text(document, encoding='utf-8')

if '--no-preview' in sys.argv:
    print('Built four pages in _site.')
    sys.exit(0)

# Portable review copy: four views, embedded assets, browser back/forward support.
views = ''.join(f'<div data-preview-page="{key}"' + ('' if key == 'about' else ' hidden') + '>' + CONTENTS[key] + '</div>' for key, _, _ in PAGES)
preview = head('About') + '<body data-preview="true">' + header('about') + '<main class="page" id="main">' + views + '</main>' + FOOTER + '<script src="content.js"></script><script src="script.js"></script></body></html>\n'
preview = preview.replace('<link rel="stylesheet" href="styles.css">', '<style>' + (DIST / 'styles.css').read_text() + '</style>')
for script in ['content.js', 'script.js']:
    preview = preview.replace(f'<script src="{script}"></script>', '<script>' + (DIST / script).read_text() + '</script>')
for key, file, _ in PAGES:
    preview = preview.replace(f'href="{file}"', f'href="#{key}"')
for file, mime in [('jiaxiang-lakeside.jpg', 'image/jpeg'), ('favicon.svg', 'image/svg+xml'), (CV, 'application/pdf')]:
    preview = preview.replace(file, f'data:{mime};base64,' + b64encode((DIST / file).read_bytes()).decode())
PREVIEW.parent.mkdir(exist_ok=True)
PREVIEW.write_text(preview, encoding='utf-8')
print('Generated four static pages and the self-contained paginated preview.')
