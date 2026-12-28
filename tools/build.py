from pathlib import Path
from html import escape
import argparse,json,shutil
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'src/catalog.json').read_text());BASE=D['base_url'];PREFIX=urlparse(BASE).path
S=D['specimens']
E=lambda value:escape(str(value),quote=True)
def url(route=''):return PREFIX+route
def img(name,alt):return f'<img src="{url("assets/"+name+".svg")}" width="1200" height="900" alt="{E(alt)}">'
def page(title,description,route,body,section='',missing=False):
    links=''.join(f'<a href="{url(path)}"'+(' aria-current="page"' if key==section else '')+f'>{label}</a>' for key,path,label in [('home','','Index'),('specimens','specimens/','Specimens'),('lab','lab/','Type Lab'),('notes','notes/','Field Notes')])
    canon='<meta name="robots" content="noindex">' if missing else f'<link rel="canonical" href="{BASE+route}"><meta property="og:url" content="{BASE+route}">'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)} — Counterform</title><meta name="description" content="{E(description)}"><meta property="og:title" content="{E(title)} — Counterform"><meta property="og:description" content="{E(description)}"><meta name="theme-color" content="#caff38"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; img-src 'self'; connect-src 'none'; form-action 'none'; object-src 'none'; base-uri 'none'">{canon}<link rel="icon" href="{url('assets/favicon.svg')}"><link rel="stylesheet" href="{url('assets/style.css')}"><script type="module" src="{url('assets/app.mjs')}"></script></head><body><a class="skip" href="#main">Skip to content</a><header><a class="brand" href="{url()}">COUNTERFORM<span>TYPE STUDIES / 01</span></a><button class="menu" data-menu hidden aria-controls="site-nav" aria-expanded="false">Menu</button><nav class="nav" data-nav id="site-nav" aria-label="Primary">{links}</nav></header><div class="ticker"><span>Independent specimen exhibition / fictional demo</span><span>Typography in use — edition 01</span></div><main id="main" class="shell">{body}</main><footer><span>Counterform — original demonstration. No font files included.</span><a href="{url('privacy/')}">Privacy &amp; provenance</a></footer></body></html>'''
def mast(label,title,summary):return f'<section class="mast"><span class="label">{label}</span><h1>{title}</h1><p>{summary}</p></section>'
def cards():
 return '<div class="cards">'+''.join(f'<a class="card" href="{url("specimens/"+s["slug"]+"/")}">{img(s["slug"],"Original geometric character study in "+s["kind"]+" rhythm")}<span class="label">0{i+1} / {E(s["kind"])} / Open specimen</span><h2>{E(s["name"])}</h2><p>{E(s["caption"])}</p></a>' for i,s in enumerate(S))+'</div>'
def lab(face='interval',sample='The space between.'):
 def select(key,label,options):
  return f'<div><label for="{key}">{label}</label><select id="{key}">'+''.join(f'<option value="{E(v)}">{E(t)}</option>' for v,t in options)+'</select></div>'
 def slider(key,label,minimum,maximum,value):
  return f'<div><label for="{key}">{label}<output id="{key}-value" for="{key}">{value}</output></label><input id="{key}" type="range" min="{minimum}" max="{maximum}" value="{value}"></div>'
 controls=select('face','System specimen',[(s['slug'],s['name']+' / '+s['kind']) for s in S])+f'<div><label for="text">Sample text <span data-count></span></label><textarea id="text" maxlength="240">{E(sample)}</textarea></div>'+slider('size','Size',20,120,72)+slider('tracking','Tracking',-10,25,0)+slider('leading','Line height',90,180,115)+slider('measure','Measure',18,60,36)+select('align','Alignment',[(a,a.title()) for a in ['left','center','right']])
 controls+='<div class="button-row"><button type="button" data-reset>Reset layout</button><button type="button" data-save>Save layout</button><button type="button" data-load>Load layout</button><button type="button" data-clear>Clear saved</button></div>'
 return f'<noscript><p>The specimen remains readable; enable JavaScript for the adjustable lab.</p><p>{E(sample)}</p></noscript><section class="lab" data-lab data-face="{E(face)}" data-sample="{E(sample)}" hidden><div class="controls">{controls}</div><div class="lab-plate"><div class="plate-meta"><span>LIVE TYPE / LOCAL ONLY</span><span>CF — 01</span></div><div class="preview-wrap"><p class="preview" data-preview data-face="{E(face)}">{E(sample)}</p></div><p role="status" aria-live="polite" class="status" data-status>Layout changes stay in this tab unless you save a layout preset.</p></div></section>'
def generate(out):
 out.mkdir(parents=True,exist_ok=True);assets=out/'assets';assets.mkdir(exist_ok=True)
 for file in (ROOT/'src/assets').glob('*.svg'):shutil.copyfile(file,assets/file.name)
 for name in ['app.mjs','model.mjs','style.css']:shutil.copyfile(ROOT/'src'/name,assets/name)
 routes={}
 def put(route,html):routes[route]=html
 put('',page('Type is space','Four original studies of typographic rhythm and negative space.','',f'<section class="hero"><div><span class="label">001 / A study in letters</span><h1>Type is<br>space.</h1><p>A fictional exhibition of letters, intervals, and the shapes we leave empty. Four everyday system faces. No fonts to download.</p><a class="action" href="{url("lab/")}">Enter the live lab →</a></div><div class="hero-plate">{img("cover","Original circular counter and angular letter-like geometric form")}</div></section><section class="index-head"><h2>Specimen index</h2><span>01–04 / Edition one</span></section>{cards()}','home'))
 put('specimens/',page('Specimen index','Compare four native system typography studies.','specimens/',mast('Index / 04 plates','Specimens.','Four different rhythms, one shared question: what does the space between letters do?')+cards(),'specimens'))
 for s in S:
  route='specimens/'+s['slug']+'/'
  body=mast('Plate / '+E(s['kind']),E(s['name'])+'.',E(s['caption']))+f'<div class="detail">{img(s["slug"],"Original abstract typographic study of "+s["name"])}<article class="prose"><h2>The study</h2><p>{E(s["essay"])}</p><h2>Try this</h2><p>{E(s["exercise"])}</p><p><b>System stack:</b> <code>{E(s["stack"])}</code>. No custom font supplied.</p></article></div><section class="index-head"><h2>Live study</h2><span>Adjust locally</span></section>'+lab(s['slug'],s['sample'])
  put(route,page(s['name'],s['caption'],route,body,'specimens'))
 put('lab/',page('Live Type Lab','Adjust a local specimen using four system type stacks.','lab/',mast('Live lab / 06 variables','Type Lab.','Edit text, scale, interval, measure and alignment. The specimen responds directly; no internet connection or uploaded font needed.')+lab(),'lab'))
 put('notes/',page('Field notes','Three original notes for reading typographic space.','notes/',mast('Field notes / 03 passages','Read the gaps.','A practical short index of concepts for the specimen lab.')+'''<div class="notes"><article><span class="label">01 / Counter</span><h2>Inside a shape.</h2><p>The enclosed space in a letter helps identify its silhouette. Compare letters such as a and o at two sizes before choosing the rhythm for a line.</p></article><article><span class="label">02 / Tracking</span><h2>Between shapes.</h2><p>Tracking changes the intervals across a whole block of text, not the relation between one pair only. Try leaving enough open space for punctuation to breathe.</p></article><article><span class="label">03 / Measure</span><h2>At the edge.</h2><p>A short measure increases the number of line endings and changes where emphasis falls. Look at the white margin formed by left, centre and right alignment.</p></article></div>''','notes'))
 put('privacy/',page('Privacy and provenance','How the local specimen lab stores settings.','privacy/',mast('Transparency / Demo','Local by design.','This is a fictional type exhibition and original static template, not a commercial foundry.')+'''<article class="prose"><h2>What is stored</h2><p>The Save layout button stores only face, size, tracking, line height, measure and alignment in your browser. It never stores sample text. Clear saved removes that key. No analytics, visitor accounts, payments, comments, messages, font downloads or external network features are included.</p><h2>What is drawn</h2><p>All six SVGs use authored geometric shapes. The live text uses available system fonts; exact metrics may differ by operating system. No font files or third-party art are provided.</p></article>'''))
 put('404.html',page('Missing plate','The requested specimen route could not be found.','404.html',mast('404 / Index','Missing plate.','This plate is not in the exhibition. ')+f'<p><a class="action" href="{url()}">Return to index</a></p>',missing=True))
 for route,html in routes.items():
  file=out/(route+'index.html' if not route.endswith('.html') else route);file.parent.mkdir(parents=True,exist_ok=True);file.write_text(html+'\n')
 (out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+r+'</loc></url>' for r in routes if r!='404.html')+'</urlset>\n')
 (out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
 (out/'.nojekyll').write_text('')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'site');generate(p.parse_args().output)
