import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":1200,"height":900}); err=[]
    g.on("pageerror",lambda e:err.append(str(e))); g.goto("file://"+R+"/docs/index.html"); g.wait_for_timeout(800)
    r=g.evaluate("""()=>{const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);return {
      counterpoints:document.querySelectorAll('.cpoint').length, modules:document.querySelectorAll('.ws').length,
      exercises:document.querySelectorAll('.ws .studio').length, cards:document.querySelectorAll('details.dc').length,
      broken:[...document.querySelectorAll('a[href^="#"]')].filter(a=>a.hash.length>1&&!document.getElementById(a.hash.slice(1))).length,
      duplicates:ids.filter((x,i)=>ids.indexOf(x)!=i).length, chapter29:!!document.getElementById('ch29')}}""")
    print(r)
    assert r["counterpoints"]==8 and r["modules"]==12 and r["exercises"]==36 and r["cards"]>200 and r["chapter29"]
    assert r["broken"]==0 and r["duplicates"]==0
    g.set_viewport_size({"width":390,"height":800}); g.wait_for_timeout(300)
    assert g.evaluate("document.documentElement.scrollWidth")<=390
    assert not err,err
    print("book OK"); b.close()
