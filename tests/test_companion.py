from playwright.sync_api import sync_playwright
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U="file://"+R+"/docs/companion.html"
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={"width":1200,"height":900}); g=c.new_page(); err=[]
    g.on("pageerror",lambda e:err.append(str(e))); g.goto(U)
    r=g.evaluate("""()=>{const k=[...document.querySelectorAll('[data-k]')].map(e=>e.dataset.k);return {fields:k.length,dup:k.filter((x,i)=>k.indexOf(x)!=i).length,broken:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).length,ex:document.querySelectorAll('.ex').length,mods:[...document.querySelectorAll('main section[id^=w]')].filter(s=>/^w\\d+$/.test(s.id)).length}}""")
    print(r); assert r["dup"]==0 and r["broken"]==0 and r["ex"]==41 and r["mods"]==12
    g.fill('[data-k="w1e1-work"]',"my sketch"); g.check('[data-k="done-w1"]'); g.select_option('[data-k="me-prog"]',"Six weeks"); g.click("#addentry"); g.fill('[data-k="e2-text"]',"second")
    g.reload(); assert g.input_value('[data-k="w1e1-work"]')=="my sketch" and g.is_checked('[data-k="done-w1"]') and g.input_value('[data-k="me-prog"]')=="Six weeks" and g.input_value('[data-k="e2-text"]')=="second"
    g.click("#copy"); t=g.input_value("#box"); print(t); assert "my sketch" in t
    g.click("#backup"); bk=g.input_value("#box"); g.click("#clear"); g.click("#clear"); assert g.input_value('[data-k="w1e1-work"]')==""
    g.fill("#box",bk); g.click("#restore"); assert g.input_value('[data-k="w1e1-work"]')=="my sketch"
    g.fill("#box","nonsense"); g.click("#restore"); assert "does not hold" in g.inner_text("#msg")
    g.evaluate("scrollTo(0,0)"); g.evaluate("document.querySelector('#w1 details').open=true;document.documentElement.style.scrollBehavior='auto';document.querySelector('#w1 .ex').scrollIntoView()");
    # storage blocked
    c2=b.new_context(); c2.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})"); h=c2.new_page(); h.on("pageerror",lambda e:err.append(str(e))); h.goto(U); h.fill('[data-k="me-name"]',"x"); assert "not allowing" in h.inner_text("#store")
    g.set_viewport_size({"width":390,"height":800}); g.evaluate("scrollTo(0,0)"); g.click("#mb"); w=g.evaluate("document.documentElement.scrollWidth"); print("mobile",w,"errors",err); assert w<=390 and not err
    b.close()
