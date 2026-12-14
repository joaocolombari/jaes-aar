"""Render the three GitHub Pages documents with Python 3 and Pandoc."""
import os
import re
import struct
import subprocess
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)
layout = Path('tools/layout.html').read_text()
pages = {'index': 'Methods and results', 'demo': 'Interactive demonstration', 'data': 'Data and reproducibility'}
sections = ['Speech material', 'Separators', 'Gaussian widths', 'Listening examples',
            'Leakage and delay', 'Equivalent SDR', 'Model and training',
            'Time reference', 'Head rotation', 'Binaural cues', 'Statistics and data']


def render(page, content, scripts=()):
    nav = '<nav aria-label="Study">'
    for key, title in pages.items():
        current = ' aria-current="page"' if page == key else ''
        nav += f'<a href="{key}.html"{current}>{title}</a>'
    nav += '</nav>'
    js = '\n'.join(f'<script defer src="{file}?v=20261213-3"></script>' for file in scripts)
    html = (layout.replace('@label@', pages[page]).replace('@nav@', nav)
            .replace('@content@', content).replace('@scripts@', js))
    Path(page + '.html').write_text(html)


def figure(stem, label, caption):
    with Path(f"figures/{stem}.png").open("rb") as image:
        width, height = struct.unpack(">II", image.read(24)[16:24])
    return f"""<figure class="plot" id="fig-{label.lower()}">
<a href="figures/{stem}.pdf" aria-label="Open Figure {label} as PDF">
<img src="figures/{stem}.png" width="{width}" height="{height}" loading="lazy" alt="{caption}"></a>
<figcaption><a href="figures/{stem}.pdf">Fig. {label} · PDF</a> {caption}</figcaption></figure>"""


def section(i, name, body):
    html = subprocess.check_output(['pandoc','--from=markdown-smart','--to=html5',
                                    '--math-method=mathml','--wrap=none'], input=body, text=True)
    html = re.sub(r'<colgroup>.*?</colgroup>', '', html, flags=re.S)
    html = re.sub(r'<table[^>]*>', '<table>', html)
    html = html.replace('<table>', f'<div class="scroll" tabindex="0" role="region" aria-label="Table in S{i}"><table>').replace('</table>', '</table></div>')
    html = html.replace('<th ', '<th scope="col" ').replace('<th>', '<th scope="col">')
    for path in reversed(re.findall(r'href="figures/([^"]+)\.pdf"', html)):
        label = path.split('_')[0][3:]
        caption = {
            'S1a': 'Reinforcement delay relative to UNPROC.',
            'S1b': 'Reinforcement delay relative to ORACLE₀.',
            'S2a': 'Symmetric leakage relative to UNPROC.',
            'S2b': 'Symmetric leakage relative to ORACLE₀.',
            'S3': 'HASPI relative to ORACLE₀ before and after level matching.',
            'S4': 'Mean ΔMBSTOI by angular separation for the networks and MASK.',
            'S5': 'Equivalent SDR and ΔMBSTOI compared with symmetric leakage.',
            'S6': 'Widths selected on five pairs and evaluated on the sixth at each reinforcement delay.',
            'S7': 'Mean improvement in TIR divided by peak gain. Dots mark the optimal widths.',
            'S8': 'Change in MBSTOI relative to instantaneous control during repeated rotations.',
            'S9': 'Change in level-matched ΔHASPI during repeated rotations for NH, N3 and S2.',
        }[label]
        pattern = r'(<p>[^\n]*?href="figures/' + re.escape(path) + r'\.pdf".*?</p>)'
        html = re.sub(pattern, lambda match: match[1]+figure(path,label,caption), html, count=1)
    if i == 3:
        html += figure('paper_fig2_sigma_policy_delay','2','Mean ΔMBSTOI by Gaussian width and angular separation. Circles mark the observed maxima and the dashed curve gives the analytical width.')
    if i == 4:
        html += '<a class="action" href="demo.html#listen">Listen to the two paths →</a>'
    if i == 5:
        html += figure('paper_fig5_haspi','5','Mean ΔHASPI relative to UNPROC at its original level and after level matching.')
    if i == 8:
        html = html.replace('<p>Reduction in mean',figure('paper_fig3_gain_delay','3','Reinforcement delay and symmetric leakage at four peak gains. The dashed curve represents reinforcement alone at 20 dB.')+'<p>Reduction in mean')
        html += figure('paper_fig4_leakage_delay','4','Mean ΔMBSTOI with the reference timed to the direct sound. Black contours show zero improvement over UNPROC.')
    return f'<section id="s{i}" class="study"><h2><a href="#s{i}">S{i}.</a> {name}</h2>\n{html}</section>'


source = Path('SUPPLEMENT.md').read_text()
parts = re.split(r'^## S(\d+)\. (.+)$', source, flags=re.M)
assert parts[1::3] == [str(i) for i in range(1,12)]
toc = ''.join(f'<a href="#s{i}"><span>S{i}</span>{title}</a>' for i,title in enumerate(sections,1))
article = ''.join(section(int(num), name, body) for num,name,body in zip(parts[1::3],parts[2::3],parts[3::3]))
home = f"""
<header class="paper-head"><div class="wrap intro">
<div><p class="kicker">Journal of the Audio Engineering Society · Supplementary material</p>
<h1>Design Trade-Offs in Head-Controlled Augmented Auditory Reality: Selectivity, Latency, and Source Separation</h1>
<p class="byline">João V. C. Carlet, Brian N. A. R. Lahr, Vinicius M. Pepino and Ben-Hur V. Borges</p>
<p class="affiliation">University of São Paulo · São Carlos, Brazil</p></div>
{figure('paper_fig1_aar','1','Listening geometry and reinforcement of the two voices.')}</div></header>
<div class="wrap reading">
<aside class="contents" id="contents"><h2>Supplementary material</h2>
<nav aria-label="Supplementary sections">{toc}</nav>
<a class="listen-link" href="demo.html#listen">▶ &nbsp; Listen to the scene</a></aside>
<article class="study-text"><p class="summary">A listener turns toward one of two talkers. How much does reinforcing that voice help when the listener also hears it directly? We compare <a href="#s2">causal separators</a>, examine how <a href="#s8">timing affects predicted intelligibility</a> and follow the listener through <a href="#s9">a change of interlocutor</a>.</p>
{article}<a href="#contents">↑ Back to contents</a></article></div>"""
render('index',home,('reading.js',))
render('demo',Path('tools/demo.html').read_text(),('stage.js','app.js'))
render('data',Path('tools/data.html').read_text())
