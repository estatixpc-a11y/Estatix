import json,sys,os,subprocess,html,re
d=json.load(open(sys.argv[1])); t=d['tfr']; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
F='node_modules/@fontsource/'
def ff(fam,path,w): return f"@font-face{{font-family:'{fam}';src:url('{os.path.abspath(F+path)}') format('woff2');font-weight:{w}}}"
fonts=ff('Osw','oswald/files/oswald-latin-700-normal.woff2',700)+''.join(ff('Int','inter/files/inter-latin-%d-normal.woff2'%w,w) for w in (400,500,700,800))
e=html.escape
def hl(s): return re.sub(r'\*([^*]+)\*',r'<em>\1</em>',e(s))
S=d['stories']; N=len(S)+3
RED='#d7262e'
CSS=fonts+f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;background:#0b0b0c;color:#ece8e1;font-family:Int;overflow:hidden}}
.s{{width:1080px;height:1350px;position:relative;padding:72px 80px 128px;display:flex;flex-direction:column;align-items:flex-start}}
.hd{{width:100%;display:flex;justify-content:space-between;font-family:Int;font-weight:800;font-size:22px;letter-spacing:.22em;color:#8b8b90}}
.hd b{{color:#ece8e1}}
.lab{{display:inline-block;margin-top:80px;font-weight:800;font-size:23px;letter-spacing:.18em;text-transform:uppercase;padding:10px 18px;border:2px solid {RED};color:{RED}}}
h1,h2{{font-family:Osw;font-weight:700;text-transform:uppercase;line-height:.98;letter-spacing:-.5px}}
h1{{font-size:132px;margin-top:30px}}
h2{{font-size:88px;margin-top:28px}}
em{{font-style:normal;color:{RED}}}
.sub{{font-size:34px;line-height:1.42;color:#a9a6a0;margin-top:34px;max-width:860px}}
.idx{{margin-top:46px;width:100%}}.idx div{{display:flex;gap:22px;align-items:center;padding:15px 0;border-top:2px solid #232326;font-size:30px;font-weight:600}}
.idx b{{font-family:Osw;color:{RED};font-size:34px;width:40px}}
.pts{{margin-top:34px;margin-bottom:8px}}.pts div{{display:flex;gap:20px;font-size:33px;line-height:1.4;margin-bottom:22px;color:#d8d4cd}}
.pts div:before{{content:'';flex:0 0 12px;height:12px;background:{RED};margin-top:17px}}
.who{{font-size:22px;font-weight:800;letter-spacing:.16em;color:#8b8b90;text-transform:uppercase;margin-top:6px}}.who span{{color:#ece8e1}}
.rc{{margin-top:auto;width:100%;border:2px solid #3a3a3e;padding:24px 28px;font-size:27px;line-height:1.45;color:#a9a6a0}}
.rc b{{display:block;font-size:20px;letter-spacing:.2em;color:#ece8e1;margin-bottom:6px}}
.todo{{width:100%;background:{RED};color:#fff;padding:26px 30px;font-size:29px;line-height:1.4;font-weight:600}}
.todo b{{display:block;font-size:20px;letter-spacing:.2em;font-weight:800;margin-bottom:6px;opacity:.85}}
.cue{{position:absolute;left:80px;right:80px;bottom:62px;display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#8b8b90}}
.cue span:last-child{{color:#ece8e1}}
.chk{{margin-top:34px;width:100%}}.chk div{{display:flex;gap:24px;align-items:center;padding:22px 0;border-bottom:2px solid #232326;font-size:34px;font-weight:600}}
.chk b{{font-family:Osw;font-size:46px;color:{RED};width:50px}}
.cta{{margin-top:70px;font-size:38px;font-weight:700}}
.nn{{margin-top:16px;font-size:28px;color:#a9a6a0}}
.btn{{display:inline-block;margin-top:34px;background:{RED};color:#fff;font-weight:800;letter-spacing:.14em;font-size:28px;padding:22px 40px}}
.fs{{font-family:Osw;font-size:120px;line-height:1;text-transform:uppercase;margin-top:auto;margin-bottom:60px}}
.src{{position:absolute;left:80px;right:80px;bottom:62px;font-size:20px;color:#6e6e73;line-height:1.5}}
"""
def hd(i): return f"<div class=hd><b>THE FIGHTER REALTOR</b><span>{i+1:02d} / {N:02d}</span></div>"
def page(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=s>{body}</div></body></html>"
P=[]
idx=''.join(f"<div><b>{k+1}</b>{e(s['title'])}</div>" for k,s in enumerate(S))
P.append(page(hd(0)+f"<span class=lab>{e(t['cover_label'])} · {e(d['week'].replace('Week of ',''))}</span><h1>{hl(t['cover_title'])}</h1><p class=sub>{e(t['cover_sub'])}</p><div class=idx>{idx}</div><div class=cue><span>Pune Real Estate News</span><span>SWIPE →</span></div>"))
for k,s in enumerate(S):
    pts=''.join(f"<div>{e(p)}</div>" for p in s['points'])
    P.append(page(hd(k+1)+f"<span class=lab>{e(t['labels'][k])}</span><h2>{hl(t['titles'][k])}</h2><div class=pts>{pts}</div><p class=who>Matters to: <span>{e(' · '.join(s['who']))}</span></p><div class=rc><b>REALITY CHECK</b>{e(t['reality'][k])}</div><div class=todo><b>WHAT YOU SHOULD DO</b>{e(s['todo'])}</div><div class=cue><span>{k+1} of {len(S)}</span><span>{e(t['cues'][k])}</span></div>"))
chk=''.join(f"<div><b>{k+1}</b>{e(p)}</div>" for k,p in enumerate(d['take_points']))
P.append(page(hd(N-2)+f"<span class=lab>The verdict</span><h2>{hl(t['verdict'])}</h2><p class=sub style='margin-top:26px'>Before you pay a token or sign, check:</p><div class=chk>{chk}</div><div class=cue><span>One more →</span><span>SWIPE →</span></div>"))
P.append(page(hd(N-1)+f"<span class=lab>Every Monday</span><h2>Pune property news. <em>No noise.</em></h2><p class=cta>{e(t['cta'])}</p><p class=nn>Numbers, not noise.</p><span class=btn>SAVE &amp; SHARE</span><p class=fs>Fight <em>smart.</em></p><p class=src>Sources: {e(d['sources'])}. General information only, not legal, tax or investment advice.</p>"))
for i,p in enumerate(P):
    fn=os.path.abspath(f"{out}/tfr-{i+1:02d}.html"); open(fn,'w').write(p)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1350','--virtual-time-budget=2000',f'--screenshot={out}/tfr-{i+1:02d}.png','file://'+fn],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
print(len(P),'slides')
