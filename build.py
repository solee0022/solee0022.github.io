import json, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_D = json.loads((ROOT / 'profile.json').read_text())
D = {**SITE_D, **SITE_D.get('cv', {})}
D['links'] = {k: v for k, v in D['links'].items() if k not in ('DBLP', 'ORCID')}
D['links']['GitHub'] = 'https://github.com/solee0022'
D['email'] = 'imsol2277@gmail.com'
D['location'] = 'Seoul, South Korea'
D['service'] = [x for x in D['service'] if x.get('title') and '[' not in x['title']]
OUT = ROOT / 'dist'
OUT.mkdir(exist_ok=True)
e = html.escape
def detail_text(value):
    return e(value).replace('\n', '<br/>').replace('cum laude', '<i>cum laude</i>')
links = ' '.join(f'<a href="{e(url)}">{e(label)}</a>' for label, url in D['links'].items())

def papers():
    result = []
    for p in D['publications']:
        authors = e(p['authors']).replace('Solee Im', '<strong>Solee Im</strong>')
        result.append(f'''<article class="paper"><div class="paper-meta"><b>{e(p['year'])}</b><span>{e(p['tag'])}</span></div><h3><a href="{e(p['url'])}">{e(p['title'])}</a></h3><p class="authors">{authors}</p><p class="venue">{e(p['venue'])}, {e(p['year'])}{' · Poster' if p.get('status') == 'Poster' else ''}</p><a class="paper-link" href="{e(p['url'])}">Paper & publication details ↗</a></article>''')
    return '\n'.join(result)

def entries(key):
    if key == 'experience':
        rows = []
        for x in D[key]:
            role, _, organization = x['title'].partition(' · ')
            team, *responsibilities = x['detail'].split('\n')
            bullets = '<ul>'+''.join('<li>'+e(item)+'</li>' for item in responsibilities)+'</ul>' if responsibilities else ''
            rows.append('<div class="entry"><div><strong style="font-weight:650">• '+e(role)+', '+e(organization)+'</strong><p><em>'+e(team)+'</em> · Seoul, South Korea</p>'+bullets+'</div><time>'+e(x['dates'])+'</time></div>')
        return ''.join(rows)
    return ''.join(f'<div class="entry"><div><strong>{("• " if key == "education" else "")}{e(x["title"])}</strong><p>{detail_text(x["detail"])}</p></div><time>{e(x["dates"])}</time></div>' for x in D[key])

def additional_section(key, title):
    items = []
    for p in D.get(key, []):
        authors = e(p['authors']).replace('Solee Im', '<strong>Solee Im</strong>')
        link = f'<a class="paper-link" href="{e(p["url"])}">Publication details ↗</a>' if p.get('url') else ''
        items.append(f'<article class="paper"><div class="paper-meta"><b>{e(p.get("year", p["venue"].split()[-1]))}</b><span>{e(p.get("tag", ""))}</span></div><h3>{e(p["title"])}</h3><p class="authors">{authors}</p><p class="venue">{e(p["venue"])} · {e(p["status"])}</p>{link}</article>')
    return '<section><div class="section-head"><h2>'+title+'</h2></div>'+''.join(items)+'</section>'

review_html = additional_section('under_review', 'Manuscripts Under Review').replace('</section>', '<p class="note">* Equal contribution (co-first authors).</p></section>')
poster_html = ''

sections = ''.join(f'<section id="{key}"><div class="section-head"><h2>{label}</h2>{('<span>To be completed</span>' if any('[' in x['title'] for x in D[key]) else '')}</div>{entries(key)}</section>' for key, label in [('experience','Employment'),('education','Education'),('awards','Honors & Awards'),('service','Academic Service')])
head = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Solee Im — academic homepage, publications, and curriculum vitae."><link rel="stylesheet" href="style.css">'
from home import render
(OUT / 'index.html').write_text(render(SITE_D))
cv = f'''{head}<title>Solee Im | Curriculum Vitae</title></head><body><main class="cv-page"><div class="toolbar"><a href="index.html">← Homepage</a><a href="Solee_Im_CV.pdf" download>Download PDF ↓</a><button onclick="window.print()">Print CV</button></div><h1>{e(D['name'])}</h1><p class="note">{e(D['location'])} · <a href="mailto:{e(D['email'])}">{e(D['email'])}</a></p><div class="social">{links}</div><section><h2>Education</h2>{entries('education')}</section><section><h2>Research Interests</h2><p>{e('; '.join(D['interests']))}.</p></section><section><h2>Research &amp; Industry Experience</h2>{entries('experience')}</section><section><h2>Conference Publications</h2>{papers()}<p class="note">* Equal contribution (co-first authors).</p></section>{review_html}<section><h2>Honors &amp; Awards</h2>{entries('awards')}</section><section><h2>Teaching &amp; Academic Service</h2>{entries('service')}</section></main></body></html>'''
# Share homepage typography, colors, and theme preference with the online CV.
cv_styles = '''
.cv-page{max-width:1040px;margin:0 auto;padding:0 42px 40px}.cv-page .toolbar{position:sticky;top:0;z-index:10;display:flex;align-items:center;flex-wrap:wrap;gap:12px 22px;min-height:76px;margin-bottom:42px;padding:12px 0;background:var(--header);border-bottom:1px solid var(--line);font-size:16px}.toolbar>a:first-child{margin-right:auto}.toolbar button{font:inherit;cursor:pointer}.toolbar .print-button{border:1px solid var(--border);border-radius:4px;background:transparent;color:var(--ink);padding:7px 12px;min-height:44px}.cv-page h1{font-size:38px;margin-bottom:8px}.cv-page>p{margin-bottom:12px}.cv-page .social{flex-direction:row;flex-wrap:wrap;gap:12px 22px;margin:18px 0}.cv-page .note{font-size:16px;line-height:1.7;color:var(--muted)}.cv-page .draft{margin:18px 0 32px}.cv-page section{margin:32px 0}.cv-page h2{font-size:28px;margin:0 0 18px;padding-top:28px;border-top:1px solid var(--line)}.cv-page .section-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;border-top:1px solid var(--line);padding-top:28px}.cv-page .section-head h2{padding:0;border:0}.cv-page .section-head>span{font-size:14px;color:var(--muted)}.cv-page .paper{padding:20px 0;border-bottom:1px solid var(--line)}.cv-page .paper:last-of-type{border-bottom:0}.cv-page .paper h3{font-size:19px;font-weight:600;line-height:1.5;margin:0 0 9px}.cv-page .paper-meta{font-size:14px;letter-spacing:0;gap:12px}.cv-page .paper-meta b{color:var(--accent);font-weight:600}.cv-page .authors{font-size:16px;margin-bottom:8px}.cv-page .venue{font-size:16px;color:var(--muted);margin-bottom:12px}.cv-page .entry{padding:14px 0;border-bottom:1px solid var(--line);align-items:baseline}.cv-page .entry:last-child{border-bottom:0}.cv-page .entry strong{font-size:17px;font-weight:500}.cv-page .entry p,.cv-page .entry time{font-size:16px;color:var(--muted);margin:4px 0 0}.cv-page .entry time{white-space:nowrap;font-variant-numeric:tabular-nums}.cv-page footer{margin-top:36px}
@media(max-width:760px){.cv-page{padding:0 22px 28px}.cv-page .toolbar{gap:8px 14px;margin-bottom:30px;font-size:14px}.cv-page .toolbar>a:first-child{flex-basis:100%}.cv-page .toolbar .theme-toggle{margin-left:auto}.cv-page h1{font-size:32px}.cv-page h2{font-size:26px}.cv-page .section-head{flex-wrap:wrap;gap:0 12px}.cv-page .entry{align-items:flex-start}.cv-page .entry time{white-space:normal}.cv-page .paper-meta{flex-wrap:wrap}}
@media print{html{color-scheme:light!important}.cv-page{padding:0;margin:0;max-width:none;color:#222;font-size:10pt}.cv-page .toolbar,.cv-page .draft{display:none!important}.cv-page h1{font-size:26pt}.cv-page h2{font-size:16pt;break-after:avoid}.cv-page .paper h3{font-size:11pt}.cv-page .note,.cv-page .authors,.cv-page .venue,.cv-page .entry strong,.cv-page .entry p,.cv-page .entry time{font-size:10pt;color:#444}.cv-page .paper,.cv-page .entry{break-inside:avoid}.cv-page a{color:#222}.cv-page .paper-link{border:0;padding:0}.cv-page section{margin:18px 0}@page{size:A4;margin:18mm}}
'''
cv_styles += '.cv-page h2{font-size:23px;border-top:0;border-bottom:1px solid var(--ink);padding:0 0 6px;letter-spacing:.025em}.cv-page .entry strong{font-weight:650}.cv-page .paper{padding-left:16px;position:relative}.cv-page section{margin:18px 0}.cv-page .paper{padding-top:12px;padding-bottom:12px}.cv-page .toolbar{margin-bottom:20px}.cv-page .paper:before{content:"•";position:absolute;left:0;top:12px}'
cv_styles += '.cv-page{line-height:1.3}.cv-page .entry p,.cv-page .entry li,.cv-page .paper h3,.cv-page .authors,.cv-page .venue,.cv-page .note{line-height:1.3}.cv-page .entry>div>p{margin-left:16px}.cv-page .entry ul{list-style-type:circle;padding-left:34px;font-size:16px}.cv-page .entry li{padding-left:0}.cv-page h2{font-variant:small-caps;letter-spacing:0}'
cv = cv.replace('<link rel="stylesheet" href="style.css">', '<script src="theme.js"></script><link rel="stylesheet" href="home.css"><style>'+cv_styles+'</style>')
cv = cv.replace('<button onclick="window.print()">Print CV</button>', '<button class="print-button" onclick="window.print()">Print CV</button><button class="theme-toggle" type="button" aria-label="Switch to dark mode" aria-pressed="false"><span class="theme-icon" aria-hidden="true">☾</span><span class="theme-label">Dark</span></button>')
(OUT / 'cv.html').write_text(cv)

import sys
if '--web-only' in sys.argv:
    print('Built website; existing PDF preserved.')
    sys.exit(0)

# Research-focused CV inspired by the supplied Eugenie Lai resume.
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, Table, TableStyle, HRFlowable, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4 as letter
from reportlab.lib.enums import TA_RIGHT

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import hashlib, urllib.request
font_dir = OUT / 'assets' / 'fonts'
font_dir.mkdir(parents=True, exist_ok=True)
font_path = font_dir / 'cmunrm.ttf'
if not font_path.exists():
    urllib.request.urlretrieve('https://raw.githubusercontent.com/dominictarr/computer-modern/master/serif/cmunrm.ttf', font_path)
if hashlib.sha256(font_path.read_bytes()).hexdigest() != '3deb3c529a46d391eaad2e2b896824013d4e1922419c91ab6cb75c40db97c3f2':
    raise ValueError('Unexpected CV font contents')
pdfmetrics.registerFont(TTFont('CMU', str(font_path)))
font_path = font_dir / 'cmunbx.ttf'
if not font_path.exists():
    urllib.request.urlretrieve('https://raw.githubusercontent.com/dominictarr/computer-modern/master/serif/cmunbx.ttf', font_path)
if hashlib.sha256(font_path.read_bytes()).hexdigest() != '643afcc8fc9a526cd060f37459f050f03156f0a593779d87b8ad21f937757a31':
    raise ValueError('Unexpected CV font contents')
pdfmetrics.registerFont(TTFont('CMU-Bold', str(font_path)))
font_path = font_dir / 'cmunti.ttf'
if not font_path.exists():
    urllib.request.urlretrieve('https://raw.githubusercontent.com/dominictarr/computer-modern/master/serif/cmunti.ttf', font_path)
if hashlib.sha256(font_path.read_bytes()).hexdigest() != 'acd86b2806441b277361e1dfe2d64c26038ba727c6e69fbdfff6ddb8f6446478':
    raise ValueError('Unexpected CV font contents')
pdfmetrics.registerFont(TTFont('CMU-Italic', str(font_path)))
font_path = font_dir / 'cmunbi.ttf'
if not font_path.exists():
    urllib.request.urlretrieve('https://raw.githubusercontent.com/dominictarr/computer-modern/master/serif/cmunbi.ttf', font_path)
if hashlib.sha256(font_path.read_bytes()).hexdigest() != '570dbbba9377d7d2fbdf544ae0dfd751614d90446a6229e7cf4b6a4cf97349ab':
    raise ValueError('Unexpected CV font contents')
pdfmetrics.registerFont(TTFont('CMU-BoldItalic', str(font_path)))
pdfmetrics.registerFontFamily('CMU',normal='CMU',bold='CMU-Bold',italic='CMU-Italic',boldItalic='CMU-BoldItalic')

styles = {
 'body': ParagraphStyle('Body',fontName='CMU',fontSize=10,leading=13),
 'name': ParagraphStyle('Name',fontName='CMU-Bold',fontSize=18,leading=21),
 'right': ParagraphStyle('Right',fontName='CMU',fontSize=10,leading=13,alignment=TA_RIGHT),
 'section': ParagraphStyle('Section',fontName='CMU',fontSize=12,leading=12,spaceBefore=4,spaceAfter=1,keepWithNext=True),
 'responsibility': ParagraphStyle('Responsibility',fontName='CMU',fontSize=10,leading=13,leftIndent=20,bulletIndent=9,bulletFontName='CMU',bulletFontSize=7),
 'paper_detail': ParagraphStyle('PaperDetail',fontName='CMU',fontSize=10,leading=13,leftIndent=11),
 'paper': ParagraphStyle('Paper',fontName='CMU',fontSize=10,leading=13,leftIndent=11,firstLineIndent=0,bulletIndent=0),
}
def para(text,sty='body'):
 text=text.replace('–','-').replace('—','-')
 return Paragraph(text[2:] if sty=='paper' and text.startswith('• ') else text,styles[sty],bulletText='•' if sty=='paper' else None)
def row(left,right,name=False,indent=0):
 t=Table([[para(left,'name' if name else 'body'),para(right,'right')]],colWidths=[letter[0]-236,168],hAlign='LEFT')
 t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(0,-1),indent),('LEFTPADDING',(1,0),(1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
 return t
story=[row(e(D['name']),'<link href="mailto:'+e(D['email'])+'">'+e(D['email'])+'</link>',True),row('<link href="https://solee0022.github.io">solee0022.github.io</link> | '+' | '.join('<link href="'+e(u)+'">'+e(k)+'</link>' for k,u in D['links'].items()),e(D['location'])),Spacer(1,3)]
def section(label):
 rule = HRFlowable(width='100%',thickness=.6,color='black',spaceAfter=2)
 rule.keepWithNext = True
 smallcaps=' '.join(word[0].upper()+'<font size=10>'+word[1:].upper()+'</font>' if len(word)>1 else word for word in label.split())
 story.extend([para(smallcaps,'section'),rule])
section('Education')
for x in D['education']:
 institution,_,location=x['title'].partition(' @ ')
 detail=x['detail'].split('\n')
 parts=[row('• <b>'+e(institution)+'</b>',e(location)),row('<i>'+e(detail[0])+'</i>',e(x['dates']),indent=11)]
 if len(detail)>1:
  parts[1]=row('<i>'+e(detail[0])+'</i> · '+e(detail[1]),e(x['dates']),indent=11)
 if institution=='POSTECH':
  parts.append(para('<i>Advised by Prof. Gary Geunbae Lee, Prof. Jungseul Ok, and Prof. Yunsu Kim</i>','paper_detail'))
 story.append(KeepTogether(parts+[Spacer(1,3)]))
section('Research Interests')
story.append(para(e('; '.join(D['interests']))+'.'))
section('Research & Industry Experience')
for x in D['experience']:
 role,_,org=x['title'].partition(' · ')
 team, *responsibilities = x['detail'].split('\n')
 items = [row('• <b>'+e(role)+', '+e(org)+'</b>',e(x['dates'])),para('<i>'+e(team)+'</i> · Seoul, South Korea','paper_detail')]
 items += [Paragraph(e(item), styles['responsibility'], bulletText='o') for item in responsibilities]
 story.append(KeepTogether(items+[Spacer(1,3)]))
section('Conference Publications')
for p in D['publications']:
 authors=e(p['authors']).replace('Solee Im','<b>Solee Im</b>')
 title='<b><link href="'+e(p['url'])+'">'+e(p['title'])+'</link></b>'
 venue=e(p['venue'])+', '+p['year']+(' (Poster)' if p.get('status')=='Poster' else '')
 story.append(KeepTogether([para('• '+title,'paper'),para(authors,'paper_detail'),para('<i>'+venue+'</i>','paper_detail'),Spacer(1,3)]))
story.append(para('* Equal contribution (co-first authors).'))
# Flow continuously without a forced page break.
section('Manuscripts Under Review')
for p in D.get('under_review',[]):
 authors=e(p['authors']).replace('Solee Im','<b>Solee Im</b>')
 story.append(KeepTogether([para('• <b>'+e(p['title'])+'</b>','paper'),para(authors,'paper_detail'),para('<i>Under review, '+e(p['venue'])+'</i>','paper_detail'),Spacer(1,3)]))
story.append(para('* Equal contribution (co-first authors).'))
for key,label in [('awards','Honors & Awards'),('service','Teaching & Academic Service')]:
 section(label)
 for x in D[key]:
  story.append(KeepTogether([row('• <b>'+e(x['title'])+'</b> — '+e(x['detail']),e(x['dates'])),Spacer(1,3)]))
def footer(c,doc):
 c.setFont('CMU',9)
 c.drawString(48,25,'Solee Im | Curriculum Vitae')
 c.drawRightString(letter[0]-48,25,str(doc.page))
doc=SimpleDocTemplate(str(OUT/'Solee_Im_CV.pdf'),pagesize=letter,leftMargin=34,rightMargin=34,topMargin=24,bottomMargin=30,title='Solee Im - Curriculum Vitae',author='Solee Im')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('Built homepage, online CV, and research-focused PDF CV.')
