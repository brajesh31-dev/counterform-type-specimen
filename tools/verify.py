#!/usr/bin/env python3
"""Inspect generated HTML, route/selections, local URLs and original SVG assets."""
import argparse,hashlib,json,re,subprocess,tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse,unquote
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parents[1];NS='http://www.w3.org/2000/svg'
def require(ok,msg):
    if not ok:raise AssertionError(msg)
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.ids=[];self.tags=[];self.links=[];self.resources=[];self.refs=[];self.images=[];self.meta={};self.canon=[];self.h1=0;self.title=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.tags.append((tag,a))
        if 'id'in a:self.ids.append(a['id'])
        if tag=='a' and 'href'in a:self.links.append(a['href'])
        if tag in {'img','script','iframe','audio','video'} and 'src'in a:self.resources.append(a['src'])
        if tag=='link' and 'href'in a:
            if a.get('rel')=='canonical':self.canon.append(a['href'])
            else:self.resources.append(a['href'])
        if tag=='meta':
            key=a.get('name') or a.get('property') or a.get('http-equiv')
            if key:self.meta[key]=a.get('content','')
        if tag=='label' and 'for'in a:self.refs.append(a['for'])
        for k in ['aria-controls','aria-labelledby','aria-describedby']:
            if k in a:self.refs+=a[k].split()
        if tag=='img':self.images.append(a)
        if tag=='h1':self.h1+=1
        if tag=='title':self.title+=1
def svg_markup(raw,name):
    root=ElementTree.fromstring(raw);require(root.tag=='{'+NS+'}svg','SVG root namespace: '+name)
    for url in re.findall(r"""https?://[^\s"'<>]+""",raw,re.I):
        p=urlparse(url)
        require(url==NS and p.scheme=='http' and p.hostname=='www.w3.org' and p.netloc=='www.w3.org' and p.path=='/2000/svg' and not p.query and not p.fragment,'External SVG reference '+name)
    for element in root.iter():
        require(element.tag.rsplit('}',1)[-1].lower() not in {'script','image','foreignobject'},'Embedded SVG content '+name)
        for attr,value in element.attrib.items():
            key=attr.rsplit('}',1)[-1].lower()
            require(not key.startswith('on'),'SVG event handler '+name)
            if key in {'href','src'}:require(re.fullmatch(r'#[A-Za-z_][A-Za-z0-9_.-]*',value),'Unsafe SVG href '+name)
            for ref in re.findall(r'url\(\s*([^)]*?)\s*\)',value,re.I):require(re.fullmatch(r'#[A-Za-z_][A-Za-z0-9_.-]*',ref),'Nonlocal SVG paint '+name)
def regressions():
    svg_markup('<svg xmlns="'+NS+'"><rect filter="url(#shadow)"/></svg>','valid namespace')
    bad=['http://wwwXw3Xorg/2000/svg','http://www.w3.org.invalid/2000/svg','http://www.w3.org/2000/svg/extra','http://www.w3.org@elsewhere.invalid/2000/svg','https://www.w3.org/2000/svg','http://www.w3.org/2000/svg?q=1']
    cases=['<svg xmlns="'+NS+'"><g data-ref="'+url+'"/></svg>' for url in bad]
    cases+=['<svg xmlns="'+NS+'"><image href="#local"/></svg>','<svg xmlns="'+NS+'"><g style="fill:url(//example.invalid/x)"/></svg>','<svg xmlns="'+NS+'"><g onclick="a()"/></svg>']
    for raw in cases:
        try:svg_markup(raw,'rejection regression')
        except AssertionError:continue
        raise AssertionError('Bad SVG accepted')
def hashes(path):return {p.relative_to(path).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in path.rglob('*') if p.is_file()}
def verify(site):
    d=json.loads((ROOT/'src/catalog.json').read_text());base=urlparse(d['base_url']);pages=sorted(site.rglob('*.html'));canon=[];links=0;images=0;ids=0;labs=0
    require(len(pages)==6+len(d['specimens']),'Unexpected route count')
    for file in pages:
        path=file.relative_to(site).as_posix();page=Page();page.feed(file.read_text())
        require(page.h1==page.title==1,'Single heading/title '+path)
        require(len(set(page.ids))==len(page.ids),'Duplicate ID '+path);ids+=len(page.ids)
        require(set(page.refs)<=set(page.ids),'Missing ARIA or label reference '+path)
        require('main'in page.ids and '#main'in page.links,'Skip target '+path)
        require(page.meta.get('description') and page.meta.get('viewport'),'Metadata incomplete '+path)
        require("connect-src 'none'" in page.meta['Content-Security-Policy'] and "form-action 'none'" in page.meta['Content-Security-Policy'],'CSP boundary '+path)
        if path=='404.html':require(page.meta.get('robots')=='noindex' and not page.canon,'404 indexing')
        else:require(len(page.canon)==1 and page.canon[0].startswith(d['base_url']),'Canonical '+path);canon+=page.canon
        for href in page.links+page.resources:
            u=urlparse(href);require(not u.scheme and not u.netloc,'External link/resource '+href)
            if u.path.startswith(base.path):dest=site/unquote(u.path[len(base.path):])
            elif u.path:dest=file.parent/unquote(u.path)
            else:dest=file
            if dest.is_dir():dest=dest/'index.html'
            require(dest.resolve().is_relative_to(site.resolve()) and dest.is_file(),'Broken/escaped route '+path+':'+href)
            if u.fragment:
                p=Page();p.feed(dest.read_text());require(unquote(u.fragment) in p.ids,'Broken anchor '+href)
            links+=1
        for img in page.images:
            require('alt'in img and img.get('width')=='1200' and img.get('height')=='900','Image accessibility '+path);images+=1
        require(not any(t in {'audio','video','iframe','embed','object','form'} for t,_ in page.tags),'Unexpected media or registration form')
        lab=[a for t,a in page.tags if 'data-lab' in a]
        if lab:
            require(len(lab)==1 and 'hidden' in lab[0],'Lab defaults hidden without JS')
            require({'face','text','size','tracking','leading','measure','align'}<=set(page.ids),'Lab control roster')
            labs+=1
    require(len(set(canon))==len(canon),'Duplicate canonical')
    actual=[n.text for n in ElementTree.parse(site/'sitemap.xml').findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    require(len(actual)==len(canon) and set(actual)==set(canon),'Sitemap canonical mismatch')
    require(d['base_url']+'sitemap.xml' in (site/'robots.txt').read_text(),'Robots')
    regressions();svgs=sorted((site/'assets').glob('*.svg'))
    for p in svgs:svg_markup(p.read_text(),p.name)
    require(len(svgs)==len(d['specimens'])+2,'SVG roster')
    require(labs==len(d['specimens'])+1,'Lab route count')
    for name in ['app.mjs','model.mjs']:
        p=site/'assets'/name;subprocess.run(['node','--check',str(p)],check=True)
        require(not re.search(r'\b(fetch|XMLHttpRequest|sendBeacon|AudioContext|WebSocket|window\.open|eval)\s*\(',p.read_text()),'Unexpected runtime behavior '+name)
    app=(site/'assets/app.mjs').read_text();require(app.count('localStorage.setItem(')==1 and "storageKey='counterform-preset-v1'" in app,'Unexpected storage boundary')
    print(f'PASS {len(pages)} pages, {len(canon)} canonical sitemap routes, {links} local links/resources, {ids} unique page IDs, {images} image references, {len(svgs)} original SVGs, {labs} lab entrypoints; 9 SVG security regressions.')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--site',type=Path,default=ROOT/'site');ap.add_argument('--deterministic',action='store_true');a=ap.parse_args();verify(a.site.resolve())
    if a.deterministic:
        with tempfile.TemporaryDirectory() as d:
            x=Path(d)/'a';y=Path(d)/'b'
            for p in (x,y):subprocess.run(['python3',str(ROOT/'tools/build.py'),'--output',str(p)],check=True)
            require(hashes(x)==hashes(y)==hashes(a.site),'Generated build not deterministic or stale')
            print('PASS two fresh builds byte-identical to generated site.')
if __name__=='__main__':main()
