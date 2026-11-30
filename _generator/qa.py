import asyncio,sys,json,io
from collections import Counter
from playwright.async_api import async_playwright
import http.server,threading,functools,socketserver
from PIL import Image
import imagehash
BASEURL=sys.argv[1] if len(sys.argv)>1 else None
if not BASEURL:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
    socketserver.TCPServer.allow_reuse_address=True
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',8982),functools.partial(Q,directory='/workspace/wilfordpropane/site')); threading.Thread(target=srv.serve_forever,daemon=True).start()
    BASEURL='http://127.0.0.1:8982/'
PAGES=['index','propane','products','showroom','about','faq','contact','404']
fails=[]
def F(m): fails.append(m); print('FAIL',m)
IGN=('google','maps','gstatic','permissions policy')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            for rm in ['no-preference','reduce']:
                ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion=rm,timezone_id='America/New_York')
                pg=await ctx.new_page(); errs=[]
                pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
                pg.on('pageerror',lambda e: errs.append('PAGEERROR '+str(e)))
                for n in PAGES:
                    errs.clear()
                    r=await pg.goto(BASEURL+(n+'.html'),wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(600)
                    if n!='404' and r.status!=200: F(f'{n} status {r.status}')
                    H=await pg.evaluate('document.body.scrollHeight')
                    for y in range(0,H+900,450): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60)
                    await pg.wait_for_timeout(2800)
                    res=await pg.evaluate('''()=>{
                      const W=document.documentElement.clientWidth,sw=document.documentElement.scrollWidth;
                      const broken=[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src'));
                      const hidden=[...document.querySelectorAll('[data-r],.stagger>*,.split-h,.hero [data-h],.burner .tongue')].filter(e=>e.offsetParent!==null&&parseFloat(getComputedStyle(e).opacity)<0.99).length;
                      const words=[...document.querySelectorAll('.split-h .w>span')].filter(s=>getComputedStyle(s).transform!=='none'&&!getComputedStyle(s).transform.startsWith('matrix(1, 0, 0, 1, 0, 0)')).length;
                      const counters=[...document.querySelectorAll('[data-count]')].map(c=>[c.dataset.v+(c.dataset.suf||''),c.textContent]);
                      const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent);
                      const imgs=[...document.images].filter(i=>i.getAttribute('src')&&!/\\.svg/.test(i.getAttribute('src'))).map(i=>i.currentSrc||i.src);
                      const titles=[document.title,(document.querySelector('meta[name=description]')||{}).content];
                      const h1=document.querySelectorAll('h1').length;
                      const ring=[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);return s.position==='fixed'&&s.pointerEvents==='none'&&s.borderRadius.includes('50%')}).length;
                      const st=[...document.querySelectorAll('[data-status] span')].map(s=>s.textContent);
                      const txt=document.body.innerText;
                      const brace=/\\{[A-Z_]+\\}/.test(txt);
                      const banned=['$12','3.8','Saturday 8','Sat 8','aggregateRating','15,000','100,000','Kiplinger, a trusted','1956','D&D','U-Haul','AA Propane','★'].filter(k=>(txt+ld.join(' ')).includes(k));
                      const tongues=[...document.querySelectorAll('.stage')].map(s=>{const r=s.getBoundingClientRect();const t=[...s.querySelectorAll('.tongue')].map(x=>x.getBoundingClientRect());return t.length?Math.max(...t.map(q=>Math.max(r.left-q.left,q.right-r.right,r.top-q.top,q.bottom-r.bottom))):0});
                      return {W,sw,broken,hidden,words,counters,ld,imgs,titles,h1,ring,st:st[0],brace,banned,tongues}}''')
                    tag=f'{n}@{w}/{rm}'
                    if res['sw']>res['W']: F(f'{tag} overflow {res["sw"]}>{res["W"]}')
                    if res['broken']: F(f'{tag} broken {res["broken"]}')
                    if res['hidden']: F(f'{tag} hidden after scroll {res["hidden"]}')
                    if res['words']: F(f'{tag} split words not revealed {res["words"]}')
                    if res['brace']: F(f'{tag} unformatted placeholder in text')
                    if res['banned']: F(f'{tag} banned content {res["banned"]}')
                    if any(t>40 for t in res['tongues']): F(f'{tag} flame ring spills out of stage {res["tongues"]}')
                    for want,got in res['counters']:
                        if want!=got: F(f'{tag} counter {want}!={got}')
                    if res['h1']!=1: F(f'{tag} h1 count {res["h1"]}')
                    if res['ring']: F(f'{tag} possible cursor ring')
                    e2=[e for e in errs if not any(k in e.lower() for k in IGN)]
                    if e2: F(f'{tag} console {e2[:3]}')
                    for s in res['ld']:
                        try: json.loads(s)
                        except Exception as ex: F(f'{tag} bad json-ld {ex}')
                    rep=[k for k,v in Counter(u.split('/')[-1].rsplit('-',1)[0] for u in res['imgs']).items() if v>1]
                    if rep: F(f'{tag} repeated photo {rep}')
                    if n=='index' and w==1440 and rm=='no-preference': print('status text:',res['st'])
                    if w==390 and rm=='no-preference' and n=='index':
                        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300); await pg.click('.burger'); await pg.wait_for_timeout(700)
                        ok=await pg.evaluate("(()=>{const m=document.querySelector('.mnav');return m.classList.contains('open')&&getComputedStyle(m).visibility==='visible'})()")
                        if not ok: F('mobile menu did not open')
                        await pg.click('.burger'); await pg.wait_for_timeout(500)
                        mb=await pg.evaluate("(()=>{scrollTo(0,900);return new Promise(r=>setTimeout(()=>r(document.querySelector('.mbar').classList.contains('show')),700))})()")
                        if not mb: F('mobile call bar not shown')
                    if n=='index':
                        v=await pg.evaluate("(()=>{const l=document.querySelector('.veil');return getComputedStyle(l).visibility})()")
                        if v!='hidden': F(f'{tag} intro veil still visible')
                        if not await pg.evaluate("document.querySelector('.hero').classList.contains('go')"): F(f'{tag} hero never started')
                        await pg.evaluate("document.querySelector('.car').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
                        q="[...document.querySelectorAll('.car .dots button')].findIndex(b=>b.getAttribute('aria-current')==='true')"
                        c0=await pg.evaluate(q); await pg.click('.car .nx'); await pg.wait_for_timeout(300)
                        cur=await pg.evaluate(q); n_=await pg.evaluate("document.querySelectorAll('.car .slide').length")
                        if cur!=(c0+1)%n_: F(f'{tag} carousel {c0} -> {cur}')
                    if n=='faq':
                        tot=await pg.evaluate("document.querySelectorAll('.faq details').length")
                        await pg.fill('#fsearch','recertif'); await pg.wait_for_timeout(300)
                        c=await pg.evaluate("[...document.querySelectorAll('.faq details')].filter(i=>!i.hidden).length")
                        mk=await pg.evaluate("document.querySelectorAll('.faq mark').length")
                        if not (1<=c<tot) or not mk: F(f'{tag} faq search shows {c}/{tot} marks {mk}')
                        await pg.fill('#fsearch','zzzz'); await pg.wait_for_timeout(200)
                        if await pg.evaluate("document.querySelector('.empty').hidden"): F(f'{tag} empty state missing')
                        await pg.fill('#fsearch',''); await pg.wait_for_timeout(200)
                        if await pg.evaluate("[...document.querySelectorAll('.faq details')].filter(i=>!i.hidden).length")!=tot: F(f'{tag} faq reset')
                    if n=='contact':
                        await pg.evaluate("document.querySelector('#req').scrollIntoView()")
                        await pg.click('#req button[type=submit]'); await pg.wait_for_timeout(200)
                        if await pg.evaluate("document.querySelector('#req .err').hidden"): F(f'{tag} form validation missing')
                        await pg.fill('#name','Test Person'); await pg.fill('#phone','904-555-0100'); await pg.fill('#addr','1 Main St, Orange Park')
                        await pg.click('#req input[name=own][value^=Another] + span'); await pg.click('#req input[value="Service or repair"] + span')
                        await pg.evaluate("(()=>{const r=document.querySelector('#tank');r.value=25;r.dispatchEvent(new Event('input'))})()")
                        m=await pg.evaluate("document.querySelector('#req')._build()")
                        o=await pg.evaluate("document.querySelector('#tankout').textContent")
                        if 'Service or repair' not in m or '25%' not in m or 'Another company' not in m or o!='25%': F(f'{tag} form message wrong {m!r} {o}')
                        await pg.click('#req input[value=Emergency] + span'); await pg.wait_for_timeout(100)
                        if await pg.evaluate("document.querySelector('.emnote').hidden"): F(f'{tag} emergency note missing')
                        sms=await pg.evaluate("document.querySelector('#req').dataset.sms")
                        if sms!='+19042642311': F(f'{tag} sms target {sms}')
                        if w==1440 and rm=='no-preference': print('form msg:',m.replace('\n',' | '))
                    if w==1440 and rm=='no-preference':
                        hs=[]
                        for u in set(res['imgs']):
                            data=await (await pg.request.get(u)).body()
                            hs.append((u.split('/')[-1],imagehash.phash(Image.open(io.BytesIO(data)))))
                        for i in range(len(hs)):
                            for j in range(i+1,len(hs)):
                                if hs[i][1]-hs[j][1]<10: F(f'{n} near-duplicate {hs[i][0]} {hs[j][0]} d={hs[i][1]-hs[j][1]}')
                        print(n,'ok imgs',len(hs),'|',res['titles'][0][:70],'| desc',len(res['titles'][1] or ''))
                await ctx.close()
        await b.close()
asyncio.run(main())
print('FAILS',len(fails))
