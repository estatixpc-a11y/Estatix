import json,sys,os,subprocess,html,base64
d=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
F='node_modules/@fontsource/'
def ff(fam,path,w,st='normal'): return f"@font-face{{font-family:'{fam}';src:url('{os.path.abspath(F+path)}') format('woff2');font-weight:{w};font-style:{st}}}"
fonts=''.join([ff('Jakarta','plus-jakarta-sans/files/plus-jakarta-sans-latin-%d-normal.woff2'%w,w) for w in (400,600,700,800)])+ff('Playfair','playfair-display/files/playfair-display-latin-700-normal.woff2',700)+ff('Playfair','playfair-display/files/playfair-display-latin-600-italic.woff2',600,'italic')
logo='data:image/png;base64,'+base64.b64encode(open('logo.png','rb').read()).decode()
e=html.escape
N=len(d['stories'])+3
CSS=fonts+"""
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:Jakarta;color:#fff;background:#051d26;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;padding:84px 84px 0;background:radial-gradient(1200px 800px at 85% -10%,#0d3a44 0%,#051d26 60%)}
.top{display:flex;justify-content:space-between;align-items:center}
.top img{height:62px}
.wk{font-size:22px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#c9a24a}
.foot{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:#8fb0ad;font-weight:600}
.dots{display:flex;gap:10px}.dots i{width:12px;height:12px;border-radius:50%;background:#2a4f55;display:block}.dots i.on{background:#c9a24a;width:34px;border-radius:8px}
.gold{color:#c9a24a}
h1{font-family:Playfair;font-weight:700;font-size:96px;line-height:1.05;margin-top:150px;letter-spacing:-.5px}
.sub{font-size:36px;line-height:1.4;color:#cfe0de;margin-top:36px;max-width:820px}
.kick{font-size:26px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:#c9a24a;margin-top:90px}
.list{margin-top:34px;border-top:2px solid #1d4248}
.list div{display:flex;gap:26px;align-items:baseline;padding:16px 0;border-bottom:2px solid #1d4248;font-size:31px;font-weight:600;color:#e9f2f1}
.list b{font-family:Playfair;color:#c9a24a;font-size:34px;min-width:44px}
.swipe{position:absolute;right:84px;bottom:112px;background:#c9a24a;color:#051d26;font-weight:800;font-size:26px;padding:18px 30px;border-radius:40px;letter-spacing:.04em}
.num{display:flex;align-items:center;gap:22px;margin-top:70px}
.num b{font-family:Playfair;font-size:120px;line-height:1;color:#c9a24a}
.tag{font-size:24px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#051d26;background:#c9a24a;padding:10px 20px;border-radius:8px}
h2{font-family:Playfair;font-weight:700;font-size:66px;line-height:1.12;margin-top:30px}
.pts{margin-top:40px}.pts div{display:flex;gap:20px;font-size:32px;line-height:1.42;color:#e3eeed;margin-bottom:22px}
.pts div:before{content:'';flex:0 0 14px;height:14px;border-radius:50%;background:#c9a24a;margin-top:16px}
.who{display:flex;gap:12px;align-items:center;margin-top:12px;font-size:24px;color:#8fb0ad;font-weight:700;letter-spacing:.1em;text-transform:uppercase}
.who span{border:2px solid #3f6a6f;color:#e3eeed;padding:8px 18px;border-radius:30px;letter-spacing:.02em;text-transform:none;font-size:25px}
.todo{position:absolute;left:84px;right:84px;bottom:130px;background:#f4efe3;color:#051d26;border-radius:24px;padding:30px 36px;font-size:31px;line-height:1.42;font-weight:600}
.todo p{font-size:22px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#8a6a1f;margin-bottom:8px}
.chk div{display:flex;gap:22px;align-items:center;font-size:36px;font-weight:600;padding:26px 0;border-bottom:2px solid #1d4248;color:#e9f2f1}
.chk div:before{content:'✓';flex:0 0 56px;height:56px;border-radius:50%;background:#c9a24a;color:#051d26;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:30px}
.cta{margin-top:60px;background:#c9a24a;color:#051d26;border-radius:28px;padding:44px 48px}
.cta .u{font-family:Playfair;font-size:62px;font-weight:700}
.cta p{font-size:31px;font-weight:600;margin-top:10px}
.row{display:flex;gap:18px;margin-top:40px}.row div{flex:1;border:2px solid #2a4f55;border-radius:22px;padding:28px;font-size:29px;font-weight:700;color:#e9f2f1;text-align:center}
.row div span{display:block;font-size:44px;margin-bottom:8px}
.disc{margin-top:46px;font-size:22px;line-height:1.5;color:#7f9d9a}
"""
def dots(i): return '<div class="dots">'+''.join('<i class="on"></i>' if k==i else '<i></i>' for k in range(N))+'</div>'
def page(i,body):
    return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=s><div class=top><img src='{logo}'><span class=wk>{e(d['week'])}</span></div>{body}<div class=foot><span>{e(d['url'])}</span>{dots(i)}</div></div></body></html>"
pages=[]
lst=''.join(f"<div><b>{k+1}</b>{e(s['title'])}</div>" for k,s in enumerate(d['stories']))
pages.append(page(0,f"<p class=kick>Pune Real Estate News</p><h1 style='margin-top:22px;font-size:86px'>{e(d['cover_title'])}</h1><p class=sub>{e(d['cover_sub'])}</p><div class=list>{lst}</div><div class=swipe>Swipe →</div>"))
for k,s in enumerate(d['stories']):
    pts=''.join(f"<div>{e(p)}</div>" for p in s['points'])
    who=''.join(f"<span>{e(w)}</span>" for w in s['who'])
    pages.append(page(k+1,f"<div class=num><b>{k+1:02d}</b><span class=tag>{e(s['tag'])}</span></div><h2>{e(s['title'])}</h2><div class=pts>{pts}</div><div class=who>Matters to {who}</div><div class=todo><p>What you should do</p>{e(s['todo'])}</div>"))
chk=''.join(f"<div>{e(p)}</div>" for p in d['take_points'])
pages.append(page(N-2,f"<p class=kick>The Estatix take</p><h2 style='font-size:76px;margin-top:22px'>{e(d['take_title'])}</h2><p class=sub style='font-size:31px;margin-top:24px'>Before you pay a token or sign, check:</p><div class='chk' style='margin-top:20px'>{chk}</div>"))
pages.append(page(N-1,f"<p class=kick>Every Monday</p><h2 style='font-size:78px;margin-top:22px'>Pune property news, <span style='font-style:italic;font-weight:600' class=gold>explained simply.</span></h2><div class=cta><div class=u>{e(d['url'])}</div><p>Read the full article with all sources</p></div><div class=row><div><span>🔖</span>Save</div><div><span>↗</span>Share</div><div><span>💬</span>Ask us</div></div><p class=disc>Sources: {e(d['sources'])}. General information only, not legal, tax or investment advice.<br>Estatix Property Consultants LLP · Pune</p>"))
for i,p in enumerate(pages):
    fn=os.path.abspath(f"{out}/slide-{i+1:02d}.html"); open(fn,'w').write(p)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1350','--virtual-time-budget=2000',f'--screenshot={out}/slide-{i+1:02d}.png','file://'+fn],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
print(len(pages),'slides')
