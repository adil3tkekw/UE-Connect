import os,re
PAGES=[("index.html","Overview"),("research.html","Problem & Research"),("design.html","Design Exploration"),("prototyping.html","Prototyping & Iteration"),("final.html","Final Design"),("reflection.html","Reflection"),("team.html","Team")]
def cur(f,fn): return ' aria-current="page"' if f==fn else ''
def page(fn,title,body):
    nav="".join(f'<a href="{f}"{cur(f,fn)}>{t}</a>' for f,t in PAGES)
    i=[f for f,_ in PAGES].index(fn)
    pn='<div class="pn">'+(f'<a href="{PAGES[i-1][0]}">&larr; {PAGES[i-1][1]}</a>' if i>0 else '<span></span>')+(f'<a href="{PAGES[i+1][0]}">{PAGES[i+1][1]} &rarr;</a>' if i<len(PAGES)-1 else '<span></span>')+'</div>'
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · UE Connect · CS 350</title><meta name="description" content="UE Connect: a campus app that helps University of Evansville students find people and activities. CS 350 project portfolio, Fall 2026."><link rel="stylesheet" href="assets/style.css"></head><body>
<header class="site"><div class="in"><a class="brand" href="index.html">UE Connect</a><nav>{nav}</nav></div></header><main>{body}{pn}</main>
<footer>CS 350 Introduction to HCI · University of Evansville · Fall 2026 · Hriddhan (Ray) Gupta, Adilet Sharshekeev, Bakhrom Nasurullaev</footer></body></html>'''
    open(fn,"w",encoding="utf-8").write(html)
def yt(id,t): return f'<div class="video"><iframe src="https://www.youtube.com/embed/{id}" title="{t}" loading="lazy" allowfullscreen></iframe></div>'
def fig(src,cap,alt=None): return f'<figure><img src="assets/{src}" alt="{alt or cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
def ba(n,issue,ev,b,a): return f'<div class="card"><h3><span class="num">{n}</span>{issue}</h3><p><b>Evidence:</b> {ev}</p><div class="ba"><div class="row"><div class="b"><span class="tag">Before</span>{b}</div><div class="a"><span class="tag">After</span>{a}</div></div></div></div>'
exec(open("pages.py",encoding="utf-8").read())
