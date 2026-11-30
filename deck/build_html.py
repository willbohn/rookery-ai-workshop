"""Build the canonical stand-alone talk from original captures, game and slide text."""
import base64,html,json,mimetypes
from pathlib import Path
from io import BytesIO
from PIL import Image
r=Path(__file__).resolve().parents[1];d=r/'deck';assets={};E=html.escape

def asset(path):
    key=path.name
    if key not in assets:
        data=path.read_bytes();mime=mimetypes.guess_type(key)[0]
        if path.suffix=='.png':
            buf=BytesIO();Image.open(path).convert('RGB').save(buf,'WEBP',quality=89);data=buf.getvalue();mime='image/webp'
        assets[key]='data:'+mime+';base64,'+base64.b64encode(data).decode()
    return key

def pic(key,label,zoom=False):
    asset(r/f'evidence/game/{key}.png');return f'<figure><figcaption>{E(label)}</figcaption><div class="{"crop" if zoom else "portrait"}"><img data-img="{key}.png" alt="{E(label)}"></div></figure>'

def video(key,poster,label,term=False):
    img=d/f'media/{poster}.png' if term else r/f'evidence/game/{poster}.png';asset(img);asset(d/f'media/{key}.mp4');return f'<figure><figcaption>{E(label)}</figcaption><video muted playsinline controls preload="none" data-clip="{key}.mp4" data-cover="{poster}.png" aria-label="{E(label)}"></video></figure>'

def gamebutton(case,n,steps):return f'<button class="try" data-case="{case}" data-n="{n}" data-step="{steps}">Open playable scene ↗</button>'
slides=[]
for i,(tag,title,desc,kind,a) in enumerate(json.loads((d/'slides.json').read_text()),1):
    note=''; cls='spread';btn=''
    if i in (6,10,13):
        key={6:'source',10:'moved',13:'tired'}[i];media=video('term-'+key,'term-'+key,'Terminal capture · '+{'source':'inspect the generated function','moved':'compare the reward edit','tired':'rerun with a different file'}[key],True);cls='terminal';note={6:'First check for missing items. Then pay the cost. Only then give the reward.',10:'New player: 3 of 5 done; blocked at quest 4. Returning player: 5 of 5 done.',13:'Both players stop at quest 2. Each needs 1 energy and has 0.'}[i]
    elif i in (2,7,8,12):
        if i==8: media=video('moved-0','moved-0','New · no incubator')+video('moved-1','moved-1','Returning · one spare');btn=gamebutton('moved',0,3)
        elif i==7: media=video('original-0','original-0','Original rules · new player')+pic('original-1','Original rules · returning player')
        elif i==12:media=video('tired-0','tired-0','New · low energy')+pic('tired-1','Returning · low energy');btn=gamebutton('tired',0,1)
        else: media=pic('quest3','Quest 3 · original reward')+pic('quest4','Quest 4 · hatch action');btn=gamebutton('original',0,2)
        note=a[-1]
    elif i==14:
        cls='words';note=a[-1];media='<table><tr><th>Game rules</th><th>New player</th><th>Returning player</th></tr><tr><td>Original</td><td>Finished all 5</td><td>Finished all 5</td></tr><tr><td>Reward moved</td><td>Blocked at quest 4</td><td>Finished all 5</td></tr><tr><td>Less energy</td><td>Blocked at quest 2</td><td>Blocked at quest 2</td></tr></table>'
    elif kind=='hero':media=pic(a[0],'In-game capture · Lantern Shoals');note=a[1]
    elif kind=='zoom':cls='wide';media=pic(a[0],a[1],True)+pic(a[2],a[3],True);btn=gamebutton('moved',1,3) if i==9 else ''
    elif kind=='quote':cls='words';media='<blockquote>'+E(a[0])+'</blockquote>';note=a[1]
    else:cls='words';media='<dl>'+''.join('<dt>'+E(k)+'</dt><dd>'+E(v)+'</dd>' for k,v in zip(a[::2],a[1::2]))+'</dl>'
    slides.append(f'<section class="{cls}" id="s{i}"><div class="tag">{E(tag)}</div><div class="body"><article><h1>{E(title)}</h1><p>{E(desc)}</p><aside>{E(note)}</aside>{btn}</article><div class="media">{media}</div></div></section>')
page=(d/'stage.html').read_text().replace('<!--SLIDES-->',''.join(slides)).replace('/*ASSETS*/',json.dumps(assets)).replace('/*GAME*/',json.dumps((r/'Rookery.html').read_text()).replace('<','\\u003c'))
(r/'Present-Rookery.html').write_text(page)
