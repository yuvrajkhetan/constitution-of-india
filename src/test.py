import asyncio, subprocess, sys
# the official text against the edition's own text first: a failure here means text has been lost or garbled
_tc = subprocess.run([sys.executable, "check_text.py"], capture_output=True, text=True)
print(_tc.stdout.strip())
from playwright.async_api import async_playwright
URL="http://localhost:8766/preview.html"
Q=["Article 21","21a","voting age","money bill","who appoints the governor","freedom of religion","election of president","anti-defection","seventh schedule","42nd amendment","part ixa","\"equal protection\"","GST","citizenship","Keralam","privacy"]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1280,"height":900})
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(URL); await pg.wait_for_timeout(1500)
    await pg.keyboard.press("/")
    for q in Q:
      await pg.fill("#sq", q); await pg.wait_for_timeout(120)
      r=await pg.eval_on_selector_all(".res", "els=>els.slice(0,3).map(e=>e.querySelector('.k').textContent+' | '+e.querySelector('.t').textContent.slice(0,45))")
      print(f"{q!r:28} ->", r)
    await pg.keyboard.press("Escape")
    n=await pg.evaluate("""async()=>{const C=JSON.parse(document.getElementById('core').textContent);const bad=[];const go=async h=>{location.hash=h;await new Promise(r=>setTimeout(r,0));};
      for(const a of C.arts){await go('#art-'+a[0]);if(!document.querySelector('.ahead h1'))bad.push(a[0]); if(!a[3]&&!document.querySelector('.plain'))bad.push('nosum-'+a[0]);}
      for(const s of C.sch){await go('#sch-'+s.k);if(!document.querySelector('.blocks'))bad.push(s.k)}
      for(const p of C.parts){await go('#part-'+p.n);if(!document.querySelector('.lt'))bad.push('part'+p.n)}
      for(const t of C.themes){await go('#theme-'+t.id);if(!document.querySelector('.lt'))bad.push('th'+t.id)}
      for(const h of ['#glossary','#amendments','#amend-42','#saved','#contents','#preamble','#next-amendment','#']){await go(h);if(!document.querySelector('#view .view'))bad.push(h)}
      return [C.arts.length,bad]}""")
    print("routes", n, "errors", errs)
    # the text as it stood: every earlier version of every article opens from its own link (#art-334@1980), with its
    # banner, and its text in place of today's (or the note that it could not be rebuilt)
    vv=await pg.evaluate("""async()=>{const C=JSON.parse(document.getElementById('core').textContent);const bad=[];let k=0;
      const wait=async f=>{for(let i=0;i<100&&!f();i++)await new Promise(r=>setTimeout(r,20));return f();};
      for(const [n,fs] of Object.entries(C.vf)){for(let i=1;i<fs.length;i++){
        const y=fs[i].slice(0,4), tok=(fs.findIndex(x=>x<=y+'-12-31')===i)?y:fs[i];
        location.hash=(n==='Preamble'?'#preamble':'#art-'+n)+'@'+tok;
        const ok=await wait(()=>document.querySelector('#vbox .ban'));
        const vt=document.querySelector('#vtext'), na=document.querySelector('#vbox .ban.na');
        const sel=document.querySelector('#vbox .st.sel, #vbox .vs-y');
        if(!ok||!sel||(!na&&(!vt||vt.hidden||!vt.textContent.trim()))||(document.querySelector('#text')&&!document.querySelector('#text').hidden))bad.push(n+'@'+tok);
        else k++;}}
      return [k,bad.slice(0,20),bad.length]}""")
    print("earlier versions", vv, "errors", errs)
    assert not vv[2] and not errs, ("earlier versions", vv, errs)
    # theme flow
    await pg.goto(URL+"#theme-rights"); await pg.wait_for_timeout(300)
    await pg.click(".group a.row >> nth=2"); await pg.wait_for_timeout(200)
    print("themebar:", await pg.inner_text(".themebar") if await pg.query_selector(".themebar") else None)
    await pg.click("[data-save]"); await pg.goto(URL+"#saved"); await pg.wait_for_timeout(200)
    print("saved:", await pg.eval_on_selector_all("#view .row .num","e=>e.map(x=>x.textContent)"))
    await pg.goto(URL+"#contents"); await pg.fill("#cfilter","election"); await pg.wait_for_timeout(150)
    print("filter:", await pg.eval_on_selector_all(".trow:not([hidden]) b","e=>e.map(x=>x.textContent)"))
    print("errors", errs)
    await b.close()
asyncio.run(main())
# search quality: the 170 test questions and the 42 held-out ones, typed into the real search box (search_eval.js)
_se = [subprocess.run(["node", "search_eval.js"], env={**__import__("os").environ, "MIN_TOP3": m, "QUIET": "1", **({"SET": f} if f else {})}, capture_output=True, text=True) for f, m in ((None, "0.95"), ("audit/search_heldout.json", "0.80"))]
for r in _se: print(r.stdout.strip().splitlines()[0] if r.stdout.strip() else r.stderr[-400:], "|", (r.stdout.strip().splitlines() or [""])[-1])
if _tc.returncode: sys.exit("text check failed (see above)")
if any(r.returncode for r in _se): sys.exit("search test failed (see above)")
