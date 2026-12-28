from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
assets=ROOT/'src/assets';assets.mkdir(exist_ok=True)
# Authored paths and geometric compositions, not font outlines or stock artwork.
def plate(name,body):
    text='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" role="img"><rect width="1200" height="900" fill="#e4e1cc"/>'+body+'<path d="M25 25h60M25 25v60M1175 875h-60M1175 875v-60" stroke="#151711" stroke-width="3" fill="none"/></svg>'
    (assets/(name+'.svg')).write_text(text+'\n')
plate('interval','<path d="M100 780L405 135H450L740 780H600L510 560H320L220 780Z M350 495H480L417 325Z" fill="#171910" fill-rule="evenodd"/><path d="M810 145C650 235 650 605 890 700L1080 740L1080 680C880 600 870 250 1080 190V130Z" fill="#171910"/><circle cx="898" cy="430" r="105" fill="#caff38"/><path d="M80 820H1120" stroke="#171910" stroke-width="3"/>')
plate('datum','<rect x="90" y="100" width="510" height="700" fill="#171910"/><path d="M600 100Q1120 100 1120 450T600 800Z" fill="#171910"/><path d="M250 240H630Q930 240 930 450T630 660H250Z" fill="#caff38"/><rect x="250" y="412" width="680" height="12" fill="#171910"/>')
plate('ledger','<g stroke="#999a84" stroke-width="2">'+''.join(f'<path d="M{x} 90V810"/>' for x in range(100,1110,100))+''.join(f'<path d="M80 {y}H1120"/>' for y in range(110,820,100))+'</g><path d="M150 160H550V740H150Z M250 260V640H450V260Z M670 160H935V640H1050V740H650V640H810V290H670Z" fill="#171910" fill-rule="evenodd"/><rect x="620" y="100" width="50" height="700" fill="#caff38"/>')
plate('signal','<rect x="90" y="100" width="1020" height="700" fill="#caff38"/><path d="M165 150H470L404 565H225Z M234 610H398V767H234Z M525 160L1090 450L525 740V565L777 450L525 335Z" fill="#171910"/>')
plate('cover','<rect width="1200" height="900" fill="#171910"/><path d="M130 168H760L510 330H300V570H510L760 732H130Z" fill="#caff38"/><circle cx="770" cy="450" r="310" fill="#e4e1cc"/><circle cx="770" cy="450" r="174" fill="#171910"/><path d="M770 92V808M414 450H1126" stroke="#caff38" stroke-width="3"/><circle cx="770" cy="450" r="20" fill="#caff38"/>')
(assets/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#171910"/><path d="M50 12H12V52H50V41H23V23H50Z" fill="#caff38"/></svg>\n')
