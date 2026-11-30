#!/usr/bin/env python3
"""Generator for the Wilford Propane Gas design preview (RGWebD). Writes ../site."""
import json, shutil, html, io, re, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from icons import I
from data import *
GEN=Path(__file__).parent; OUT=GEN.parent/'site'; BR=GEN.parent/'brand'
e=html.escape
OUT.mkdir(parents=True,exist_ok=True)
for p in OUT.iterdir():
    if p.name=='.git': continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
A=OUT/'assets'; shutil.copytree(GEN/'assets'/'img',A/'img'); shutil.copytree(GEN/'assets'/'fonts',A/'fonts')
for f in ['wpg-logo.svg','wpg-mark.svg','wpg-mark-white.svg','wpg-mark-navy.svg','wpg-triangle.svg','wpg-favicon.svg']: shutil.copy(BR/f,A/f)
shutil.copy(BR/'png/favicon.ico',OUT/'favicon.ico'); shutil.copy(BR/'png/favicon-180.png',OUT/'apple-touch-icon.png')
for f in ['favicon-32.png','favicon-512.png','wpg-logo-800.png']: shutil.copy(BR/'png'/f,A/f)
shutil.copy(GEN/'src/styles.css',A/'styles.css'); shutil.copy(GEN/'src/script.js',A/'script.js')
# ---------- OG image: night-navy plate, burner glow, logo card, text ----------
import cairosvg
og=Image.new('RGB',(1200,630),(5,14,36)); gl=Image.new('RGB',(1200,630),(0,0,0)); g=ImageDraw.Draw(gl)
g.ellipse((700,40,1180,520),fill=(30,80,190)); g.ellipse((760,430,1140,760),fill=(170,70,10)); gl=gl.filter(ImageFilter.GaussianBlur(90))
from PIL import ImageChops
og=ImageChops.add(og,gl)
d=ImageDraw.Draw(og)
cx,cy,R=940,300,215
for k in range(36):
    a=2*math.pi*k/36; x=cx+R*math.sin(a); y=cy-R*math.cos(a)
    fl=Image.new('RGBA',(60,110),(0,0,0,0)); fd=ImageDraw.Draw(fl); fd.ellipse((14,10,46,104),fill=(70,150,255,190)); fd.ellipse((22,40,38,100),fill=(200,235,255,230)); fl=fl.filter(ImageFilter.GaussianBlur(4)).rotate(-math.degrees(a),expand=True)
    og.paste(fl,(int(x-fl.width/2),int(y-fl.height/2)),fl)
d.ellipse((cx-170,cy-170,cx+170,cy+170),fill=(9,22,56),outline=(70,130,230),width=2)
mk=Image.open(io.BytesIO(cairosvg.svg2png(url=str(BR/'wpg-mark-white.svg'),output_width=220))).convert('RGBA')
og.paste(mk,(cx-110,cy-110),mk)
F='/usr/share/fonts/truetype/sand-box/google/'
try:
    fd=ImageFont.truetype(F+'Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf',76); fd.set_variation_by_axes([96,30,0,800])
    fb=ImageFont.truetype(F+'Manrope/Manrope-VariableFont_wght.ttf',26); fb.set_variation_by_axes([700])
    fs=ImageFont.truetype(F+'Manrope/Manrope-VariableFont_wght.ttf',20); fs.set_variation_by_axes([800])
    d.text((64,110),'FAMILY-OWNED SINCE 1957',font=fs,fill=(121,210,255))
    d.text((60,150),'Wilford',font=fd,fill=(255,255,255)); d.text((60,235),'Propane Gas',font=fd,fill=(255,181,71))
    d.text((64,360),'Delivery · 24-hour emergency service',font=fb,fill=(236,242,255)); d.text((64,398),'Showroom & fill station · Orange Park, FL',font=fb,fill=(236,242,255))
    d.text((64,470),'(904) 264-2311',font=fd.font_variant(size=44),fill=(255,122,26))
except Exception as ex: print('og font',ex)
og.save(A/'og-image.jpg',quality=86)
# ---------- helpers ----------
PH={
 'truck':("A white propane delivery truck (photo from wilfordpropane.net)",),
 'storefront':("The Wilford Propane Gas store at 706 Kingsley Ave, Orange Park (old window prices blurred)",),
 'logs':("A propane gas log set burning in a fireplace (from wilfordpropane.net)",),
 'kitchen':("An outdoor kitchen with a built-in grill and a Big Green Egg (from wilfordpropane.net)",),
 'tech':("A gas technician at work (from wilfordpropane.net)",),
 'grill':("A stainless built-in gas grill (from wilfordpropane.net)",),
 'bge-family':("The Big Green Egg family of cookers (from wilfordpropane.net)",),
 'rinnai-units':("Rinnai tankless water heaters (from wilfordpropane.net)",),
 'bge-logo':("Big Green Egg logo",),'rinnai-logo':("Rinnai Tankless Water Heaters logo",),
 'best-of-clay':("2019 Best of Clay badge from Clay Today",),
 'hours-sign':("The business-hours sign on the door: Monday to Friday 8:00 AM to 5:00 PM, Saturday and Sunday closed",),
}
def dims(n,w=1600):
    p=A/'img'/f'{n}-{w}.webp'
    return Image.open(p).size
def pic(n,alt=None,sizes='(max-width:980px) 92vw, 46vw',eager=False,cls='',big=1600,small=800):
    alt=PH[n][0] if alt is None else alt; w,h=dims(n,big); w8,_=dims(n,small)
    ld='fetchpriority="high" ' if eager else 'loading="lazy" '
    return f'<img src="assets/img/{n}-{big}.webp" srcset="assets/img/{n}-{small}.webp {w8}w, assets/img/{n}-{big}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {ld}decoding="async"{(" class=\""+cls+"\"") if cls else ""}>'
def clay(sizes='200px'): return pic('best-of-clay',sizes=sizes,big=720,small=360)
def btn_call(cls='',label=None): return f'<a class="btn {cls}" href="{TEL}">{I["phone"]}<span class="lbl">{label or "Call "+PHONE}</span></a>'
def btn_req(cls='ghost',label='Request a delivery'): return f'<a class="btn {cls}" href="contact.html#request">{I["truck"]}<span class="lbl">{label}</span></a>'
STATUS='<span class="status" data-status><i></i><span>Mon–Fri 8 AM – 5 PM</span></span>'
FROM='<span class="chip-src">From their site</span>'
NAV=[('propane.html','Services'),('products.html','Products'),('showroom.html','Showroom'),('about.html','Our Family'),('faq.html','FAQ'),('contact.html','Contact')]
NAVM=[('index.html','Home')]+NAV
def flame(tip=False): return f'<span class="fl{" tip" if tip else ""}" aria-hidden="true"></span>'
def header(cur):
    nav=''.join(f'<a href="{f}"{" aria-current=\"page\"" if f==cur else ""}>{t}</a>' for f,t in NAV)
    navm=''.join(f'<a href="{f}"{" aria-current=\"page\"" if f==cur else ""}>{t}</a>' for f,t in NAVM)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="hdr"><div class="wrap"><a class="brand" href="index.html" aria-label="Wilford Propane Gas home"><img src="assets/wpg-mark-white.svg" width="48" height="47" alt=""><span class="bt"><b>Wilford Propane</b><small>Since 1957</small></span></a>
<nav class="nav" aria-label="Main">{nav}</nav><div class="hdr-cta"><a class="icon-btn" href="{TEL}" aria-label="Call {PHONE}">{I["phone"]}</a><a class="btn sm" href="contact.html#request">{I["truck"]}<span class="lbl">Request delivery</span></a></div>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile" aria-hidden="true">{navm}<div class="ctas">{btn_call()}{btn_req()}</div><p class="mstat">{STATUS}</p></nav>'''
def footer():
    pages=''.join(f'<li><a href="{f}">{t}</a></li>' for f,t in NAVM)
    return f'''<footer class="ftr"><div class="wrap"><div class="fgrid">
<div class="brandf"><img src="assets/wpg-mark-white.svg" width="120" height="118" alt="WPG, Wilford Propane Gas" loading="lazy"><p>{TAGLINE}. Residential and commercial propane, a showroom and a full-service fill station in Orange Park, family-owned since 1957.</p><div class="soc"><a class="icon-btn" href="{FB}" target="_blank" rel="noopener" aria-label="Wilford Propane Gas on Facebook">{I["fb"]}</a><a class="icon-btn" href="{TEL}" aria-label="Call Wilford Propane Gas">{I["phone"]}</a><a class="icon-btn" href="{DIR}" target="_blank" rel="noopener" aria-label="Directions to Wilford Propane Gas">{I["dir"]}</a></div></div>
<div><h4>Explore</h4><ul>{pages}</ul></div>
<div><h4>Visit</h4><ul><li><a href="{DIR}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></li><li><a href="{TEL}">{PHONE}</a></li><li>Serving {", ".join(AREAS[:-1])} &amp; {AREAS[-1]}</li></ul></div>
<div><h4>Hours</h4><ul><li>Mon–Fri: 8 AM – 5 PM</li><li>Sat–Sun: Closed</li><li>24-hour emergency on-call service for customers</li><li>{STATUS}</li></ul></div>
</div><div class="bigword" aria-hidden="true">Since 1957</div><div class="legal"><span>© 2026 Wilford Propane Gas. Photos: the business’s own website and Google listing.</span><span>Design preview by RGWebD · not the official site ({SITE_OLD.replace("http://","")})</span></div></div></footer>
<div class="mbar"><a class="btn" href="{TEL}">{I["phone"]}<span class="lbl">Call</span></a><a class="btn blue" href="contact.html#request">{I["truck"]}<span class="lbl">Request</span></a></div>
<div class="demo" role="note">Design preview by RGWebD<button type="button" aria-label="Dismiss preview note">×</button></div>'''
def stage(n=30,cap='Pilot lit since 1957',eager=True):
    import random; random.seed(7)
    tongues=''.join(f'<span class="tongue" style="--i:{i};--n:{n};--j:{random.random():.2f}">{flame(i%3==0)}</span>' for i in range(n))
    # dial: 270° tick ring, gradient arc
    r=46; C=2*math.pi*r; L=C*.75
    ticks=''.join(f'<line x1="50" y1="{50-r-3.2 if k%5==0 else 50-r-1.8}" x2="50" y2="{50-r+1}" transform="rotate({-135+k*270/50} 50 50)" stroke="{"#79D2FF" if k%5==0 else "rgba(121,210,255,.45)"}" stroke-width="{.7 if k%5==0 else .4}"/>' for k in range(51))
    nums=''.join(f'<text x="{50+(r-8)*math.sin(math.radians(-135+v*2.7)):.2f}" y="{50-(r-8)*math.cos(math.radians(-135+v*2.7))+1.4:.2f}" text-anchor="middle" font-size="3.6" fill="rgba(236,242,255,.6)" font-family="JBM,monospace">{v}</text>' for v in range(10,100,20))
    svg=f'''<svg class="ticks" viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="ga" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2F7BFF"/><stop offset=".45" stop-color="#79D2FF"/><stop offset=".75" stop-color="#FFB547"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient></defs>
<circle cx="50" cy="50" r="{r-4}" fill="none" stroke="rgba(121,210,255,.12)" stroke-width="2.2" stroke-dasharray="{(C-2*math.pi*4)*.75:.2f} 999" transform="rotate(135 50 50)"/>
<circle class="arc" cx="50" cy="50" r="{r-4}" fill="none" stroke="url(#ga)" stroke-width="2.2" stroke-linecap="round" style="--len:{2*math.pi*(r-4)*.75:.2f}" stroke-dasharray="{2*math.pi*(r-4)*.75:.2f} 999" transform="rotate(135 50 50)"/>{ticks}{nums}</svg>'''
    return f'''<div class="stage" aria-hidden="true"><div class="halo"></div><div class="burner">{tongues}</div><div class="dial">{svg}<div class="needle"></div><div class="face"><img src="assets/wpg-mark-white.svg" width="200" height="196" alt=""><span class="read">Keep-full <b>●</b></span></div></div><span class="cap">{cap}</span></div>'''
def gauge(v,lab,src,suf='',f=.86,frm=0):
    L=math.pi*80
    return f'''<div class="gauge" style="--f:{f}"><div class="gd"><svg viewBox="0 0 200 118" aria-hidden="true"><defs><linearGradient id="gg{v}" x1="0" x2="1"><stop offset="0" stop-color="#2F7BFF"/><stop offset=".5" stop-color="#79D2FF"/><stop offset=".8" stop-color="#FFB547"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient></defs>
<path class="trk" d="M20 100a80 80 0 0 1 160 0" fill="none" stroke-width="12" stroke-linecap="round"/><path class="val" d="M20 100a80 80 0 0 1 160 0" fill="none" stroke="url(#gg{v})" stroke-width="12" stroke-linecap="round" style="--len:{L:.1f}" stroke-dasharray="{L:.1f}"/>
<text x="16" y="116" font-size="10" fill="rgba(236,242,255,.5)" font-family="JBM,monospace">E</text><text x="176" y="116" font-size="10" fill="rgba(236,242,255,.5)" font-family="JBM,monospace">F</text>
<g class="nd"><path d="M100 100L100 34" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g><circle cx="100" cy="100" r="7" fill="#FF7A1A"/></svg></div>
<span class="num" data-count data-v="{v}" data-suf="{suf}" data-from="{frm}">{v}{suf}</span><div class="lab">{lab}</div><span class="src">{src}</span></div>'''
# ---------- JSON-LD ----------
OPEN_LD=[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}]
DESC="Family-owned propane company in Orange Park, FL since 1957: residential and commercial propane delivery (will-call and keep-full), 24-hour emergency on-call service for customers, a qualified in-house service department, a showroom with live-burn fireplace displays and a full-service cylinder filling and repair station."
def offer_catalog():
    def svc(n): return {"@type":"Offer","itemOffered":{"@type":"Service","name":n}}
    def prod(n,b=None,d=None):
        p={"@type":"Product","name":n}
        if b: p["brand"]={"@type":"Brand","name":b}
        if d: p["description"]=d
        return {"@type":"Offer","itemOffered":p}
    S=["Residential propane delivery (will-call or automatically scheduled, monitored routes)","Commercial propane delivery (scheduled route)","24-hour emergency on-call service (all customers, commercial and residential)","Propane tank rental or purchase, buried or above ground","Tank upkeep, repairs and replacement for rental customers","In-house gas appliance service department","New construction propane piping and tank set, working with builders","Switching help: contacting your current propane company and cancelling service","Portable tank filling by weight, on site, while you wait","RV and commercial vehicle filling","Cylinder recertification (all sizes), valve replacement and cylinder repairs","Custom hose assemblies"]
    return {"@type":"OfferCatalog","name":"Propane services and products","itemListElement":[
     {"@type":"OfferCatalog","name":"Propane services","itemListElement":[svc(n) for n in S]},
     {"@type":"OfferCatalog","name":"Appliances","itemListElement":[prod("Tankless water heaters","Rinnai",RINNAI_CLAIM),prod("Standard propane water heaters"),prod("Propane stoves"),prod("Propane clothes dryers"),prod("Back-up power generators")]},
     {"@type":"OfferCatalog","name":"Fireplaces","itemListElement":[prod("Direct-vent gas fireplace inserts"),prod("Gas fireplaces","White Mountain Hearth"),prod("Propane fireplaces","Breckenridge"),prod("Gas stoves with ceramic fiber log sets","White Mountain Hearth"),prod("Propane log sets","White Mountain Hearth"),prod("Fire glass burners")]},
     {"@type":"OfferCatalog","name":"Grills and smokers","itemListElement":[prod("Big Green Egg","Big Green Egg",BGE_CLAIM),prod("Traeger wood pellet grills (Lil Tex to built-in models)","Traeger"),prod("Traeger Commercial Grills","Traeger"),prod("Grills","Broilmaster"),prod("Grills","Blaze")]},
     {"@type":"OfferCatalog","name":"Outdoors","itemListElement":[prod("Outdoor kitchens (with Creative Design Space)"),prod("Gas chiminea, cast aluminum, 27,000 to 32,000 BTU/LP"),prod("Pool and spa heaters"),prod("Grill and BBQ accessories")]}]}
def biz():
    return {"@context":"https://schema.org","@type":["Store","LocalBusiness"],"@id":BASE+"#business","name":NAME,"alternateName":"WPG","description":DESC,"slogan":TAGLINE,
      "url":BASE,"telephone":"+1-904-264-2311","image":[BASE+"assets/img/storefront-1600.webp",BASE+"assets/og-image.jpg"],"logo":BASE+"assets/favicon-512.png",
      "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
      "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,"sameAs":[FB,TW,SITE_OLD],"foundingDate":"1957",
      "founder":{"@type":"Person","name":"Ray Wilford"},
      "areaServed":[{"@type":"City","name":f"{c}, FL"} for c in AREAS[:-1]]+[{"@type":"Place","name":"North Florida"}],
      "openingHoursSpecification":OPEN_LD,
      "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["Wheelchair accessible entrance","Wheelchair accessible parking lot","Live-burn fireplace showroom","Cylinder filling station"]],
      "award":"2019 Best of Clay (Clay Today)",
      "brand":[{"@type":"Brand","name":b} for b in ["Rinnai","Big Green Egg","Traeger","Broilmaster","Blaze","White Mountain Hearth","Breckenridge"]],
      "knowsAbout":["Propane delivery","Propane tank rental","Cylinder recertification","Tankless water heaters","Gas fireplaces","Gas appliance service"],
      "hasOfferCatalog":offer_catalog()}
def reviews_ld(): return {"@context":"https://schema.org","@type":"Store","@id":BASE+"#business","name":NAME,"review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewBody":t,"publisher":{"@type":"Organization","name":"Google"}} for n,t in REV]}
def crumbs_ld(name,f): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":name,"item":BASE+f}]}
def faq_ld(items): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
def faq(items): return '<div class="faq">'+''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in items)+'</div>'
def crumbs(n): return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span aria-current="page">{n}</span></nav>'
def phero(media,kick,h1,lead,name,ctas=None):
    return f'''<section class="phero"><div class="wrap"><div>{crumbs(name)}<p class="kicker">{kick}</p><h1 class="split-h">{h1}</h1><p class="lead" data-r>{lead}</p><div class="ctas" style="margin-top:26px" data-r>{ctas if ctas is not None else btn_call()+btn_req()}</div></div>
<div data-r="zoom">{media}</div></div></section>'''
def cta(h,sub,kick='Family-owned since 1957'):
    import random; random.seed(3)
    fl=''.join(f'<span style="--j:{random.random():.2f}">{flame(i%2==0)}</span>' for i in range(18))
    return f'''<section class="cta"><div class="flames" aria-hidden="true">{fl}</div><div class="wrap"><p class="kicker">{kick}</p><h2 class="split-h">{h}</h2><p class="lead">{sub}</p><div class="ctas">{btn_call("xl")}{btn_req("ghost xl")}</div><p style="margin-top:22px">{STATUS}</p>
<ul class="areas" aria-label="Service areas">{"".join(f"<li>{I['pin']}{a}</li>" for a in AREAS)}</ul></div></section>'''
def page(fname,title,desc,body,ld):
    canon=BASE+('' if fname=='index.html' else fname)
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}"><meta name="robots" content="index,follow">
<meta name="theme-color" content="#050E24"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" href="assets/wpg-favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}assets/og-image.jpg">
<link rel="preload" href="assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css"><script>document.documentElement.classList.add('js')</script>{lds}</head>
<body>{header(fname)}<main id="main">{body}</main>{footer()}<script src="assets/script.js" defer></script></body></html>'''
def stars(): return '<span class="stars" aria-label="5 out of 5 stars">★★★★★</span>'
# ---------- HOME ----------
MARQ=["Will-call delivery","Keep-full service","24-hour emergency service","Rent or own your tank","Cylinder fills & recertification","Live-burn fireplaces","Rinnai tankless water heaters","Big Green Egg","Traeger smokers","Custom hose assemblies","New construction & remodels","Qualified service department"]
marq=''.join(f'<li>{m}</li>' for m in MARQ)
slides=''.join(f'<div class="slide"><blockquote>{e(t)}</blockquote><cite>{e(n)} · Google review</cite></div>' for n,t in [REV[0],REV[3],REV[1],REV[2],REV[4],REV[6]])
home=f'''<div class="veil" aria-hidden="true"><div class="pv"><span class="spark"></span><span class="pf">{flame(True)}</span><img src="assets/wpg-mark-white.svg" width="96" height="94" alt=""><span class="vt">Lighting the pilot</span></div></div>
<section class="hero"><div class="wrap"><div>
<p class="kicker" data-h style="--d:1">Orange Park, FL · Since 1957</p>
<h1 data-h style="--d:2">Propane for North Florida,<em>from one family since 1957.</em></h1>
<p class="lead" data-h style="--d:3">Residential and commercial delivery, a qualified in-house service department, and a showroom and full-service fill station at 706 Kingsley Ave. Three generations of the Wilford family.</p>
<div class="ctas" data-h style="--d:4">{btn_call("xl")}{btn_req("ghost xl")}</div>
<ul class="trust" data-h style="--d:5"><li>{STATUS}</li><li>{I["award"]}2019 Best of Clay</li><li>{I["clock"]}24-hour emergency service</li></ul></div>
<div data-h style="--d:3">{stage()}</div></div></section>
<div class="marq" aria-hidden="true"><ul>{marq}{marq}</ul></div>
<section class="sec paper"><div class="wrap"><div class="shead"><p class="kicker">What we do</p><h2 class="split-h">Everything propane, <em>under one roof</em></h2><p class="lead" data-r>From the tank in your yard to the fireplace in your living room, Wilford Propane is a full-service propane company, not just a delivery truck.</p></div>
<div class="pillars stagger">
<a class="pc" href="propane.html" data-tilt><div class="ph">{pic("truck",sizes="(max-width:980px) 92vw, 400px")}</div><div class="bd"><span class="ic">{I["truck"]}</span><h3>Propane delivery</h3><p>Homes and businesses, on your schedule or on ours.</p><ul><li>{I["check"]}Will-call or keep-full service</li><li>{I["check"]}Rent or own, buried or above ground</li><li>{I["check"]}24-hour emergency on-call service</li></ul><span class="tlink">Propane service {I["arrow"]}</span></div></a>
<a class="pc" href="showroom.html" data-tilt><div class="ph">{pic("logs",sizes="(max-width:980px) 92vw, 400px")}</div><div class="bd"><span class="ic">{I["fire"]}</span><h3>Showroom &amp; hearth</h3><p>See the flames before you choose a fireplace.</p><ul><li>{I["check"]}Live-burn fireplace displays</li><li>{I["check"]}Rinnai tankless water heaters</li><li>{I["check"]}Stoves, dryers, generators &amp; more</li></ul><span class="tlink">Visit the showroom {I["arrow"]}</span></div></a>
<a class="pc" href="products.html#grills" data-tilt><div class="ph white">{pic("bge-family",sizes="(max-width:980px) 92vw, 400px",big=1600,small=800)}</div><div class="bd"><span class="ic">{I["grill"]}</span><h3>Grills &amp; fill station</h3><p>Cookers for every backyard, and tanks filled by weight.</p><ul><li>{I["check"]}Big Green Egg, Traeger, Broilmaster</li><li>{I["check"]}Cylinder fills, recerts &amp; repairs</li><li>{I["check"]}Custom hose assemblies</li></ul><span class="tlink">Grills &amp; fills {I["arrow"]}</span></div></a>
</div></div></section>
<section class="sec tight gband"><div class="wrap"><div class="gauges stagger">
{gauge(1957,"<b>Founded</b> by Ray Wilford in Orange Park","Their site",f=1,frm=1900)}
{gauge(3,"<b>Generations</b> of the Wilford family","Their site",f=.75)}
{gauge(24,"<b>Hour</b> emergency on-call service for customers","Their site",suf="-hr",f=1)}
{gauge(12,"<b>Years</b> after manufacture, cylinders need recertifying, and they do it","Their site",suf=" yrs",f=.6)}
</div></div></section>
<section class="sec paper alt"><div class="glow o" style="width:600px;height:600px;right:-200px;top:0"></div><div class="wrap split">
<div data-r="left"><div class="frame">{pic("storefront",sizes="(max-width:980px) 92vw, 560px")}<span class="tag">{I["pin"]}706 Kingsley Ave</span></div><div class="visit"><div><b>Showroom &amp; fill station</b><span class="s">706 Kingsley Ave, Orange Park · Mon–Fri 8–5</span><p style="margin:8px 0 0">{STATUS}</p></div><a class="btn blue sm" href="{DIR}" target="_blank" rel="noopener">{I["dir"]}<span class="lbl">Directions</span></a></div></div>
<div><p class="kicker">Why Wilford</p><h2 class="split-h" style="font-size:clamp(34px,4vw,56px);margin-bottom:16px">Local, honest, and <em>in-house</em></h2>
<p class="lead" data-r>Ray Wilford started the company in 1957 with a simple goal: honest service and the best pricing in North Florida. His family still runs it that way.</p>
<ul class="points stagger">
<li><span class="pi">{I["wrench"]}</span><div><h3>A real service department</h3><p>Qualified technicians who can service any gas appliance, and never sub out their work.</p></div></li>
<li><span class="pi">{I["swap"]}</span><div><h3>Switching is easy</h3><p>Stuck with another company’s tank? You’re not. They’ll even contact your current company and cancel the service for you.</p></div></li>
<li><span class="pi">{I["cyl"]}</span><div><h3>Filled by weight, while you wait</h3><p>Every tank is weighed and checked before filling. Only pay for what we pump.</p></div></li>
</ul><a class="tlink" href="about.html">Meet the family {I["arrow"]}</a></div></div></section>
<section class="sec"><div class="glow" style="width:700px;height:700px;left:-260px;top:-100px"></div><div class="wrap"><div class="shead c"><p class="kicker">Authorized &amp; recognized</p><h2 class="split-h">Brands they stand <em>behind</em></h2></div>
<div class="dealers stagger">
<div class="plq"><div class="lg">{pic("rinnai-logo",sizes="300px")}</div><q>{RINNAI_CLAIM}</q><small>Rinnai certified technicians help you pick the right model. {FROM}</small></div>
<div class="plq"><div class="lg">{pic("bge-logo",sizes="300px")}</div><q>{BGE_CLAIM}</q><small>Smoker, grill and oven in one, on display in the showroom. {FROM}</small></div>
<div class="plq"><div class="lg">{clay("140px")}</div><q>2019 Best of Clay</q><small>From Clay Today, shown on the Wilford Propane Facebook page.</small></div>
</div></div></section>
<section class="sec paper alt tight"><div class="wrap"><div class="shead c" style="margin-bottom:20px"><p class="kicker">From Google reviews</p><h2 class="split-h">Neighbors <em>say it best</em></h2></div>
<div class="car" data-r style="--x:0"><div class="vp" style="background:var(--night);color:#fff"><div class="track">{slides}</div></div><div class="nav2"><button class="pv" type="button" aria-label="Previous review" style="color:var(--ink);border-color:rgba(11,46,122,.25)">{I["left"]}</button><div class="dots"></div><button class="nx" type="button" aria-label="Next review" style="color:var(--ink);border-color:rgba(11,46,122,.25)">{I["arrow"]}</button></div></div>
<p style="text-align:center;margin-top:26px"><a class="tlink" href="about.html#reviews">More reviews {I["arrow"]}</a></p></div></section>
{cta("Need propane? <em>Call the family.</em>","Delivery, service, a tank fill or a new fireplace: one call to Orange Park handles it.")}'''
# ---------- PROPANE SERVICE ----------
USES=[("fire","Space heaters"),("water","Water heaters"),("dryer","Clothes dryers"),("flame","Fireplaces"),("gen","Back-up power generators"),("stove","Stoves, grills &amp; outdoor kitchens"),("pool","Pool &amp; spa heaters"),("sun","Lighting &amp; heating products")]
uses=''.join(f'<div class="ag"><span class="ic">{I[i]}</span><h3>{t}</h3></div>' for i,t in USES)
propane=phero(f'<div class="frame">{pic("truck",sizes="(max-width:980px) 92vw, 460px",eager=True)}<span class="tag">{I["truck"]}Will-call or keep-full</span></div>',
 'Residential &amp; commercial','Propane service, <em>done in-house.</em>',
 'A full-service propane company with over 50 years of serving customers. All services are performed by Qualified Gas Technicians, because the safety of customers and employees is the top priority.','Services')
SVC_IDX=[("residential","truck","Residential delivery"),("commercial","build","Commercial routes"),("residential","tank","Tank rental or purchase"),("emergency","clock","24-hour emergency service"),("service-dept","wrench","In-house service department"),("new-construction","house","New construction"),("switching","swap","Switching to Wilford"),("uses","flame","Propane for your home"),("portable","cyl","Portable propane fills")]
svcidx=''.join(f'<a class="ix" href="#{a}"><span class="ic">{I[i]}</span>{t}</a>' for a,i,t in SVC_IDX)
propane+=f'''<section class="sec tight ixband"><div class="wrap"><p class="kicker">Services at a glance</p><nav class="ixgrid" aria-label="Services on this page">{svcidx}</nav><p class="ixmore">Looking for appliances, fireplaces or grills? <a class="tlink" href="products.html">See all products {I["arrow"]}</a></p></div></section>
<section class="sec paper"><div class="wrap rows">
<div class="row" id="residential"><div><p class="n">01 · Residential</p><h2 class="split-h">Never run out, <em>or order when you need it</em></h2>
<p data-r>Delivery that fits different budgets and preferences. Order gas on a will-call basis when you need it, or get on an automatically scheduled route that Wilford monitors so you never run out.</p>
<ul class="ticks stagger"><li>{I["check"]}Will-call delivery</li><li>{I["check"]}Keep-full scheduled routes</li><li>{I["check"]}Buried or above-ground tanks</li><li>{I["check"]}Rent or own your tank</li></ul>
<div class="quote" data-r>Customers who rent their tank have the peace of mind to know Wilford Propane will take care of all upkeep, repairs and even replacement of the tank for the life of their service.<small>From their site</small></div></div>
<div data-r="right"><div class="tg" style="padding:26px"><svg viewBox="0 0 150 90" aria-hidden="true"><path d="M15 75a60 60 0 0 1 120 0" fill="none" stroke="rgba(121,210,255,.18)" stroke-width="10" stroke-linecap="round"/><path d="M15 75a60 60 0 0 1 120 0" fill="none" stroke="url(#tgg)" stroke-width="10" stroke-linecap="round" stroke-dasharray="160 400"/><defs><linearGradient id="tgg"><stop offset="0" stop-color="#2F7BFF"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient></defs><path d="M75 75L118 48" stroke="#fff" stroke-width="3" stroke-linecap="round"/><circle cx="75" cy="75" r="6" fill="#FF7A1A"/></svg><div><span class="tgt">Keep-full service</span><output>Monitored for you</output><p style="margin:0;color:var(--mut);font-size:15px">On an automatic route, Wilford keeps an eye on your tank so you never run out. Prefer to call when you’re low? Will-call works too.</p></div></div></div></div>
<div class="row flip" id="commercial"><div><p class="n">02 · Commercial</p><h2 class="split-h">Uninterrupted service <em>for your business</em></h2>
<p data-r>Commercial customers are always put on a scheduled route and given the assurance of uninterrupted service, so the business keeps running smoothly and unaffected by gas interruption.</p>
<p data-r>Propane is a clean, efficient, and reliable source of energy to use in your home or business. Its safe, efficient energy is ideal for a wide range of uses: central or area heat, dryers, cooking, and heating water, pools and hot tubs.</p></div>
<div data-r="left"><div class="strip tall">{pic("tech",sizes="(max-width:980px) 92vw, 560px")}</div><p style="margin-top:12px;font-size:13px;color:var(--pm)">Image from wilfordpropane.net</p></div></div>
</div></section>
<section class="sec" id="emergency"><div class="wrap"><div class="emerg" data-r><div class="clock" aria-hidden="true"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="rgba(121,210,255,.3)" stroke-width="3"/><circle cx="50" cy="50" r="44" fill="none" stroke="url(#ec)" stroke-width="5" stroke-dasharray="276" stroke-linecap="round"/><defs><linearGradient id="ec"><stop offset="0" stop-color="#2F7BFF"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient></defs><text x="50" y="58" text-anchor="middle" font-size="24" font-weight="800" fill="#fff" font-family="Fraunces,serif">24</text><g class="hand"><circle cx="50" cy="6" r="4.5" fill="#FFB547"/></g></svg></div>
<div><img class="b24" src="assets/img/badge24-221.webp" width="221" height="221" alt="Wilford Propane 24-Hour Emergency Service badge (from wilfordpropane.net)" loading="lazy"><p class="kicker" style="margin-bottom:10px">24-hour emergency service</p><h2>On call, day or night</h2><p>“{EMERG}” <span class="chip-src">From their site</span></p></div><div>{btn_call("xl")}</div></div></div></section>
<section class="sec paper alt"><div class="wrap"><div class="row"><div id="service-dept"><p class="n">03 · Service department</p><h2 class="split-h">Any gas appliance. <em>Never subbed out.</em></h2>
<p data-r>Wilford Propane offers a full service department that stands out: not many companies still perform these services in-house. Their qualified technicians are constantly receiving new training on the ever-changing market of gas appliances.</p>
<ul class="ticks one stagger"><li>{I["check"]}Can service any gas appliance</li><li>{I["check"]}Work is never subbed out</li><li>{I["check"]}24-hour emergency service department for all customers</li></ul></div>
<div id="new-construction"><p class="n">04 · New construction</p><h2 class="split-h">Building? <em>Plan for gas now.</em></h2>
<p data-r>It’s a lot more efficient and cost-effective to have a home piped and prepared for propane while it’s under construction. Wilford works easily with builders: just tell them you want gas, and they take it from there.</p>
<p data-r>Choose an out-of-sight underground tank or an above-ground tank you can easily landscape around so it’s hardly noticeable.</p></div></div></div></section>
<section class="sec" id="switching"><div class="wrap"><div class="shead c"><p class="kicker">Switching to Wilford</p><h2 class="split-h">You’re <em>not stuck</em></h2><p class="lead" data-r>Many propane users assume they must remain with the company that installed their tank. This is not true: propane gas is a public utility, and you can choose the company that’s right for you.</p><p class="lead" data-r style="margin-top:12px">{SWITCH_TXT}</p></div>
<div class="steps stagger"><div class="step"><span class="dot">1</span><div><h3>Call the office</h3><p>Reach the Orange Park office at {PHONE}, Monday to Friday, 8 to 5.</p></div></div><div class="step"><span class="dot">2</span><div><h3>They handle the old company</h3><p>Wilford will even contact your current propane company and cancel your existing service.</p></div></div><div class="step"><span class="dot">3</span><div><h3>Start with Wilford</h3><p>Pick will-call or keep-full delivery, and rent or own your tank.</p></div></div></div></div></section>
<section class="sec paper" id="uses"><div class="wrap"><div class="shead"><p class="kicker">Power your home with propane</p><h2 class="split-h">Let Wilford get you <em>started</em></h2><div class="quote" data-r>{ALT_FUEL}<small>From their site</small></div><p class="lead" data-r>Let Wilford Propane get you started with propane for your:</p></div>
<div class="agrid stagger">{uses}</div>
<div class="row" style="margin-top:70px" id="portable"><div><p class="n">Portable propane</p><h2 class="split-h" style="font-size:clamp(28px,3vw,40px)">Full when you pick it up, <em>guaranteed</em></h2><p data-r>Ever bought a 20# tank from an exchange store and wondered if it was even full? Wilford Propane Gas guarantees each tank is full when you pick it up: they fill all portable tanks by weight, on site, while you wait, at what their site calls “the best prices in the area.”</p><p data-r>{CAMPING}</p><ul class="ticks stagger"><li>{I["grill"]}Portable grills</li><li>{I["gen"]}Generators</li><li>{I["sun"]}Lanterns</li><li>{I["fire"]}Heaters</li></ul><a class="tlink" href="showroom.html#fill">About the fill station {I["arrow"]}</a></div>
<div data-r="right"><div class="frame">{pic("storefront",sizes="(max-width:980px) 92vw, 560px")}<span class="tag">{I["cyl"]}Fill station on Kingsley Ave</span></div></div></div></div></section>
{cta("Ready to switch, <em>or just low?</em>","Call the office or send a delivery request, and the family takes it from there.")}'''
# ---------- SHOWROOM ----------
MORE=[("water","Standard water heaters","A 50-gallon propane water heater gives you twice the hot water of an equivalent electric heater in half the time."),
 ("stove","Propane stoves","No temperature fluctuations or hot spots, and your stove still works when the power goes out."),
 ("dryer","Clothes dryers","Per the U.S. Department of Energy, propane dryers are about half the cost of electric to operate, and gentler on fabrics."),
 ("gen","Back-up generators","A 250-gallon tank can run a 7 kW standby generator for about five days; a 500-gallon underground tank, about 11."),
 ("pool","Pool &amp; spa heaters","Propane is cheaper and more efficient than electric for heating your pool or spa."),
 ("grill","Outdoor kitchens","Wilford covers the propane side, working with Creative Design Space throughout your outdoor kitchen project."),
 ("fire","Fire pits &amp; chimineas","Like the cast-aluminum grape-leaf chiminea with gas logs, a safety screen and adjustable flame height."),
 ("hose","Accessories","Custom hose assemblies and a full line of accessories.")]
more=''.join(f'<div class="ag"><span class="ic">{I[i]}</span><h3>{t}</h3><p>{s}</p></div>' for i,t,s in MORE)
# (products moved to products.html)
showroom=phero(f'<div class="frame">{pic("storefront",sizes="(max-width:980px) 92vw, 460px",eager=True)}<span class="tag">{I["flame"]}Showroom &amp; fill station</span></div>',
 'Showroom &amp; filling station','Come see <em>the flame.</em>',
 'A beautiful showroom with hands-on demonstrations of all their gas products, plus a full-service filling and repair station at the Orange Park store. Appliances, fireplaces, grills, smokers and fire pits: one source for all your propane needs.','Showroom')
showroom+=f'''<section class="sec paper" id="fill"><div class="wrap"><div class="row"><div><p class="n">01 · Filling station</p><h2 class="split-h">Weighed, checked, <em>filled to capacity</em></h2>
<p data-r>The fill station offers on-site filling of all portable cylinders, RVs and commercial vehicles. Everything is weighed and checked before filling to make sure your tank is in date, safe and filled to capacity. Only pay for what we pump.</p>
<ul class="ticks stagger"><li>{I["check"]}Portable cylinders</li><li>{I["check"]}RVs &amp; commercial vehicles</li><li>{I["check"]}Recertification, all sizes</li><li>{I["check"]}Valve replacement &amp; repairs</li><li>{I["check"]}Custom hose assemblies</li><li>{I["check"]}Filled while you wait</li></ul>
<div class="quote" data-r>Cylinders are required to be recertified 12 years after manufacture date, and Wilford’s offers this service for all size cylinders.<small>From their site</small></div></div>
<div data-r="right"><div class="tg" style="padding:30px;grid-template-columns:120px 1fr"><svg viewBox="0 0 60 110" aria-hidden="true" style="width:120px"><rect x="18" y="2" width="24" height="12" rx="3" fill="none" stroke="#79D2FF" stroke-width="2.5"/><path d="M10 26a10 10 0 0 1 10-10h20a10 10 0 0 1 10 10v70a10 10 0 0 1-10 10H20a10 10 0 0 1-10-10z" fill="#13265A" stroke="#79D2FF" stroke-width="2.5"/><rect x="12.5" y="40" width="35" height="64" rx="7" fill="url(#cf)"/><defs><linearGradient id="cf" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FF7A1A"/><stop offset=".6" stop-color="#FFB547"/><stop offset="1" stop-color="#79D2FF"/></linearGradient></defs><path d="M10 36h40M10 96h40" stroke="#79D2FF" stroke-width="2"/></svg><div><span class="tgt">Only pay for what we pump</span><output>By weight, on site</output><p style="margin:0;color:var(--mut);font-size:15px">Their site says Wilford guarantees each tank is full when you pick it up, at the best prices in the area. Call for today’s fill price.</p></div></div></div></div></div></section>
<section class="sec" id="showroom"><div class="glow o" style="width:700px;height:700px;right:-240px;top:10%"></div><div class="wrap"><div class="row"><div><p class="n">02 · The showroom</p><h2 class="split-h">Hands-on, <em>and burning</em></h2>
<p data-r>{SHOWROOM_TXT}</p>
<ul class="ticks one stagger">{"".join(f'<li>{I["check"]}{x}</li>' for x in SHOWROOM_PTS)}</ul>
<p data-r>{GRILL_TXT}</p>
<div class="quote" data-r>{SHOP_LOCAL}<small>From their site</small></div></div>
<div data-r="right"><div class="frame">{pic("logs",alt="A realistic propane log set burning (from wilfordpropane.net)",sizes="(max-width:980px) 92vw, 560px")}<span class="tag">{I["flame"]}Live-burn displays</span></div></div></div></div></section>
<section class="sec paper alt"><div class="wrap"><div class="shead"><p class="kicker">On the showroom floor</p><h2 class="split-h">Everything they sell, <em>in one place</em></h2><p class="lead" data-r>Every product line from their site, with the details, is on the <a href="products.html">Products page</a>.</p></div>
<div class="catgrid stagger">
<a class="cat" href="products.html#appliances"><div class="ph white">{pic("rinnai-units",sizes="(max-width:980px) 46vw, 290px")}</div><div class="bd"><h3>Appliances</h3><p>Rinnai tankless and standard water heaters, stoves, clothes dryers, back-up generators</p><span class="tlink">Appliances {I["arrow"]}</span></div></a>
<a class="cat" href="products.html#fireplaces"><div class="ph"><span class="fp-ic">{I["flame"]}</span></div><div class="bd"><h3>Fireplaces</h3><p>Direct-vent inserts, White Mountain Hearth, Breckenridge, stoves, log sets, fire glass</p><span class="tlink">Fireplaces {I["arrow"]}</span></div></a>
<a class="cat" href="products.html#grills"><div class="ph white">{pic("bge-family",sizes="(max-width:980px) 46vw, 290px")}</div><div class="bd"><h3>Grills</h3><p>Big Green Egg, Traeger, Broilmaster, Blaze</p><span class="tlink">Grills {I["arrow"]}</span></div></a>
<a class="cat" href="products.html#outdoors"><div class="ph">{pic("kitchen",sizes="(max-width:980px) 46vw, 290px")}</div><div class="bd"><h3>Outdoors</h3><p>Outdoor kitchens, fire pits &amp; chimineas, pool &amp; spa heaters</p><span class="tlink">Outdoors {I["arrow"]}</span></div></a>
</div></div></section>
{cta("Stop by the <em>showroom</em>","706 Kingsley Ave, Orange Park. Monday to Friday, 8 AM to 5 PM.","See it burning before you buy")}'''
# ---------- PRODUCTS ----------
def ext(u,t): return f'<a class="tlink" href="{u}" target="_blank" rel="noopener">{t} {I["ext"]}</a>'
CATS=[("appliances","water","Appliances"),("fireplaces","flame","Fireplaces"),("grills","grill","Grills"),("outdoors","fire","Outdoors")]
cats=''.join(f'<a href="#{a}"><span>{I[i]}</span>{t}</a>' for a,i,t in CATS)
appl=''.join(f'<div class="ag"><span class="ic">{I[i]}</span><h3>{t}</h3><p>{x}</p></div>' for i,t,x in APPL)
fpc=''.join(f'<div class="pcard"><span class="br">{b}</span><h3>{t}</h3><p>{x}</p></div>' for b,t,x in FP)
spec=''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in CHIMINEA)
products=phero(f'<div class="board"><div class="bb-main">{pic("grill",alt="A stainless built-in gas grill (from wilfordpropane.net)",sizes="(max-width:980px) 80vw, 380px",eager=True)}</div><div class="bb-logo">{pic("bge-logo",sizes="200px")}</div><ul class="bb-brands">{"".join(f"<li>{b}</li>" for b in ["Rinnai","White Mountain Hearth","Breckenridge","Big Green Egg","Traeger","Broilmaster","Blaze"])}</ul></div>',
 'Products','Your one source <em>for propane products.</em>',
 'Appliances, fireplaces, grills, smokers and fire pits, in the Orange Park showroom and available for quick ordering. Everything below is from the products page on their site.','Products')
products+=f'''<nav class="cats" aria-label="Product categories"><div class="wrap">{cats}<a href="showroom.html#fill"><span>{I["cyl"]}</span>Fill station</a></div></nav>
<section class="sec paper tight"><div class="wrap"><div class="quote" data-r style="max-width:880px">{PROD_INTRO}<small>From their site</small></div></div></section>
<section class="sec paper alt" id="appliances"><div class="wrap"><div class="shead"><p class="n">01 · Appliances</p><h2 class="split-h">Hot water, cooking, laundry <em>and back-up power</em></h2></div>
<div class="row flip" id="water"><div><h3 class="ph3">Rinnai Tankless Water Heaters</h3>
<p style="margin-bottom:16px" data-r><span class="chip-src">{RINNAI_CLAIM}</span></p>
<p data-r>{RINNAI_TXT}</p>
<ul class="ticks stagger">{"".join(f'<li>{I["check"]}{x}</li>' for x in RINNAI_PTS)}</ul>
<p class="lnks">{ext(RINNAI_URL,"Visit Rinnai")}<a class="tlink" href="{TEL}">Meet a Rinnai certified technician {I["arrow"]}</a></p></div>
<div data-r="left"><div class="prod duo">{pic("rinnai-units",sizes="(max-width:640px) 80vw, 300px")}{pic("rinnai-logo",sizes="(max-width:640px) 80vw, 260px")}</div></div></div>
<div class="agrid stagger" style="margin-top:60px">{appl}</div></div></section>
<section class="sec" id="fireplaces"><div class="glow o" style="width:700px;height:700px;right:-240px;top:10%"></div><div class="wrap"><div class="row"><div><p class="n">02 · Fireplaces</p><h2 class="split-h">Real flame, <em>none of the wood</em></h2>
<p data-r>{FP_INTRO}</p>
<ul class="ticks stagger">{"".join(f'<li>{I["check"]}{x}</li>' for x in FP_PTS)}</ul>
<p class="lnks">{ext(WMH_URL,"White Mountain Hearth")}<a class="tlink" href="showroom.html#showroom">See them burning in the showroom {I["arrow"]}</a></p></div>
<div data-r="right"><div class="frame">{pic("logs",alt="A realistic propane log set burning (from wilfordpropane.net)",sizes="(max-width:980px) 92vw, 560px")}<span class="tag">{I["flame"]}Display models in Orange Park</span></div></div></div>
<div class="pgrid stagger">{fpc}</div></div></section>
<section class="sec paper" id="grills"><div class="wrap"><div class="shead"><p class="n">03 · Grills</p><h2 class="split-h">Smokers, grills <em>and BBQ combos</em></h2><p class="lead" data-r>{GRILL_TXT}</p></div>
<div class="row flip"><div><h3 class="ph3">The Big Green Egg</h3><p style="margin-bottom:16px" data-r><span class="chip-src">{BGE_CLAIM}</span></p>
<p data-r>{BGE_TXT}</p><ul class="ticks stagger"><li>{I["check"]}Smoker</li><li>{I["check"]}Grill</li><li>{I["check"]}Oven</li><li>{I["check"]}Appetizers to desserts, year round</li></ul>
<p class="lnks">{ext(BGE_URL,"The Big Green Egg")}</p></div>
<div data-r="left"><div class="prod">{pic("bge-family",sizes="(max-width:640px) 80vw, 460px")}</div></div></div>
<div class="row" style="margin-top:70px"><div><h3 class="ph3">Traeger Wood Pellet Grills</h3><p data-r>{TRAEGER_TXT}</p>
<ul class="lines stagger">{"".join(f'<li>{x}</li>' for x in TRAEGER_LINES)}</ul>
<div class="quote" data-r>{TRAEGER_COMM}<small>From their site</small></div><p class="lnks">{ext(TRAEGER_URL,"Traeger Wood Pellet Grills")}</p></div>
<div><div class="pgrid two stagger"><div class="pcard light"><span class="br">Broilmaster</span><h3>Grills</h3><p>One of the top-of-the-line grill brands Wilford carries. Ask the store what’s on the floor.</p></div><div class="pcard light"><span class="br">Blaze</span><h3>Grills</h3><p>Also on their list of top-of-the-line grill brands. Ask the store what’s on the floor.</p></div></div>
<div class="pcard light" data-r style="margin-top:18px"><span class="br">Ask in the store</span><h3>Grills, smokers &amp; BBQ combos</h3><p>With years of BBQ experience, the staff can help you find the one that’s right for you.</p></div></div></div></div></section>
<section class="sec paper alt" id="outdoors"><div class="wrap"><div class="shead"><p class="n">04 · Outdoors</p><h2 class="split-h">Kitchens, fire <em>and warm water</em></h2></div><div class="strip" data-r style="margin-bottom:30px">{pic("kitchen",alt="An outdoor kitchen with a built-in grill and a Big Green Egg (from wilfordpropane.net)",sizes="(max-width:1240px) 96vw, 1240px")}</div>
<div class="ogrid stagger">
<div class="ag"><span class="ic">{I["grill"]}</span><h3>Outdoor kitchens</h3><p>{KITCHEN_TXT}</p></div>
<div class="ag spec"><span class="ic">{I["fire"]}</span><h3>Fire pits &amp; chimineas</h3><p>The outdoor chiminea combines a rugged grape-leaf design, a cast aluminum body and a cast iron burner with realistic gas logs.</p><table><caption class="sr">Chiminea details</caption><tbody>{spec}</tbody></table></div>
<div class="ag"><span class="ic">{I["pool"]}</span><h3>Pool &amp; spa heaters</h3><p>{POOL_TXT}</p></div>
</div>
<div class="also" data-r><h3>Also at the store</h3><ul><li>{I["hose"]}Custom hose assemblies</li><li>{I["check"]}Full line of accessories, including BBQ accessories</li><li>{I["cyl"]}Cylinder fills, recertification and repairs: <a href="showroom.html#fill">fill station</a></li></ul></div></div></section>
{cta("See it burning <em>before you buy</em>","Stop by 706 Kingsley Ave, Orange Park, Monday to Friday, 8 AM to 5 PM, or call to ask about a product.","Showroom &amp; quick ordering")}'''
# ---------- ABOUT ----------
rv=''.join(f'<figure class="rv"><span class="gsrc">Google review</span><blockquote>{e(t)}</blockquote><cite>{e(n)}</cite></figure>' for n,t in REV)
about=phero(f'<div class="frame">{pic("storefront",sizes="(max-width:980px) 92vw, 460px",eager=True)}<span class="tag">{I["pin"]}Orange Park since 1957</span></div>',
 'Our family','Three generations <em>of Wilfords.</em>',
 'Since 1957, Wilford Propane Gas Company has served North East Florida, taking great pride in providing excellent service and products to an area they call home.','Our Family')
about+=f'''<section class="sec paper"><div class="wrap"><div class="shead c"><p class="kicker">A family company</p><h2 class="split-h">The Wilford <em>story</em></h2></div>
<div class="tl"><div class="pipe"><i></i></div><div class="flm">{flame(True)}</div>
<div class="tli"><div class="yr">1957<small>The founding</small></div><div class="tx"><h3>Ray Wilford starts it</h3><p>Ray Wilford founded Wilford Propane Gas in 1957, driven by the desire to provide honest service and the best pricing in North Florida.</p></div></div>
<div class="tli"><div class="yr">2nd<small>Generation</small></div><div class="tx"><h3>Douglas carries it on</h3><p>Ray’s son Douglas Wilford carried the tradition on, developing a solid reputation throughout the area through hard work, dedication and commitment to the community.</p></div></div>
<div class="tli"><div class="yr">3rd<small>Generation</small></div><div class="tx"><h3>Doug’s children today</h3><p>Wilford Propane Gas now continues its tradition with the third generation: Doug Wilford’s children are there, proudly working hard to serve you and your family.</p></div></div>
<div class="tli"><div class="yr">2019<small>Recognition</small></div><div class="tx"><h3>Best of Clay</h3><p>Named in Clay Today’s 2019 Best of Clay, the badge the company still uses as its Facebook profile picture.</p></div></div>
</div>
<div class="quote" style="max-width:720px;margin:70px auto 0" data-r>Stop by today and speak with us and we will be happy to help you see your next propane project through.<small>The Wilford family, from their site</small></div></div></section>
<section class="sec"><div class="wrap split"><div><p class="kicker">Recognized locally</p><h2 class="split-h" style="font-size:clamp(34px,4vw,56px);margin-bottom:16px">2019 <em>Best of Clay</em></h2><p class="lead" data-r>From Clay Today. Add to that two authorized-dealer relationships, both stated on the company’s own site:</p>
<ul class="points stagger"><li><span class="pi">{I["water"]}</span><div><h3>Rinnai</h3><p>“{RINNAI_CLAIM}”</p></div></li><li><span class="pi">{I["egg"]}</span><div><h3>Big Green Egg</h3><p>“{BGE_CLAIM}”</p></div></li></ul></div>
<div data-r="right" style="max-width:380px;margin-inline:auto"><div class="plq" style="padding:30px">{clay("(max-width:640px) 70vw, 320px")}</div></div></div></section>
<section class="sec paper alt" id="reviews"><div class="wrap"><div class="shead"><p class="kicker">From Google reviews</p><h2 class="split-h">What customers <em>tell Google</em></h2><p class="lead" data-r>Word for word, first names as shown on Google.</p></div>
<div class="rgrid">{rv}</div><p style="margin-top:10px"><a class="tlink" href="{GMAPS}" target="_blank" rel="noopener">Read all reviews on Google {I["ext"]}</a></p></div></section>
{cta("Family-run, <em>since 1957</em>","Stop by the Orange Park store or give the family a call.")}'''
# ---------- FAQ ----------
faqp=phero(f'<div class="frame g">{stage(24,"Questions answered",False)}</div>','Propane FAQ','Questions, <em>answered.</em>',
 'Adapted from the Wilford Propane FAQ and service pages. Don’t see your question? Call the office.','FAQ')
faqp+=f'''<section class="sec paper"><div class="wrap" style="max-width:900px"><div class="fsearch"><label class="sr" for="fsearch">Search the FAQ</label>{I["search"]}<input id="fsearch" type="search" placeholder="Search: tank, switch, recertify…" autocomplete="off"></div>
<div class="fgroup"><h2>Service &amp; delivery</h2>{faq(FAQ_BIZ)}</div><div class="fgroup"><h2>Propane basics</h2>{faq(FAQ_PROPANE)}</div><p class="empty" hidden>No matching questions. Call {PHONE} and ask the family.</p>
<p style="margin-top:40px;color:var(--pm);font-size:14.5px">Propane facts are from the Wilford Propane FAQ, which points to <a href="https://propane.com/" target="_blank" rel="noopener">propane.com</a> for more information.</p></div></section>
{cta("Still have a <em>question?</em>","The office is open Monday to Friday, 8 AM to 5 PM.")}'''
# ---------- CONTACT ----------
NEEDS=["Propane delivery","Become a customer / switch","Service or repair","New construction","Tank fill or recertification","Showroom question","Emergency"]
seg=''.join(f'<label><input type="radio" name="need" value="{n}"{" checked" if i==0 else ""}><span>{n}</span></label>' for i,n in enumerate(NEEDS))
own=''.join(f'<label><input type="radio" name="own" value="{n}"><span>{n}</span></label>' for n in ["I rent from Wilford","I own my tank","Another company’s tank","No tank yet"])
hours=''.join(f'<tr data-d="{n}"><th scope="row">{dn}</th><td>{h}</td></tr>' for n,dn,h in HOURS)
contact=phero(f'<div class="frame">{pic("hours-sign",sizes="(max-width:980px) 92vw, 440px",eager=True)}<span class="tag">{I["clock"]}Mon–Fri 8–5</span></div>',
 'Contact &amp; requests','Call, text a request, <em>or stop by.</em>',
 f'The office at {STREET} is open Monday to Friday, 8 AM to 5 PM, and closed Saturday and Sunday. Customers have 24-hour emergency on-call service.','Contact')
contact+=f'''<section class="sec paper" id="request"><div class="wrap cgrid">
<div class="card" data-r><p class="kicker">Delivery &amp; service request</p><h2>Tell the office what you need</h2><p style="color:var(--pm)">This form doesn’t send anything by itself. It writes your request into a text message to {PHONE} that you review and send from your phone.</p>
<form id="req" class="form" data-sms="{SMS}" novalidate>
<div><label for="name">Your name</label><input id="name" name="name" autocomplete="name" required></div>
<div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel" required></div>
<div class="full"><span style="display:block;font-weight:700;font-size:14px;margin-bottom:9px">What do you need?</span><div class="seg" role="radiogroup" aria-label="What do you need?">{seg}</div></div>
<p class="note emnote" hidden style="color:#B3261E;font-weight:700">For an emergency, please call {PHONE} instead of texting. Their site offers 24-hour emergency on-call service to all customers.</p>
<div class="full"><label for="addr">Service address</label><input id="addr" name="addr" autocomplete="street-address" placeholder="Street, city"></div>
<div class="full"><span style="display:block;font-weight:700;font-size:14px;margin-bottom:9px">Your tank</span><div class="seg" role="radiogroup" aria-label="Your tank">{own}</div></div>
<div class="full tg"><svg viewBox="0 0 150 90" aria-hidden="true"><defs><linearGradient id="fg"><stop offset="0" stop-color="#2F7BFF"/><stop offset=".6" stop-color="#FFB547"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient></defs><path d="M15 75a60 60 0 0 1 120 0" fill="none" stroke="url(#fg)" stroke-width="10" stroke-linecap="round"/><text x="8" y="89" font-size="9" fill="#9fb0d0" font-family="JBM,monospace">0</text><text x="133" y="89" font-size="9" fill="#9fb0d0" font-family="JBM,monospace">100</text><g class="nd2"><path d="M75 75L75 26" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g><circle cx="75" cy="75" r="6" fill="#FF7A1A"/></svg>
<div><label for="tank" class="tgt" style="color:var(--mut);margin:0">What does your tank gauge read?</label><output id="tankout" for="tank">Not sure</output><input id="tank" name="tank" type="range" min="0" max="100" step="5" value="0" aria-describedby="tankhelp"><span id="tankhelp" style="font-size:12.5px;color:var(--mut2)">Leave at 0 if you’re not sure.</span></div></div>
<div class="full"><label for="when">Best time to reach you</label><input id="when" name="when" placeholder="e.g. weekday mornings"></div>
<div class="full"><label for="msg">Anything else?</label><textarea id="msg" name="msg" placeholder="Gate code, appliance, tank size…"></textarea></div>
<p class="err" hidden role="alert"></p>
<div class="act"><button class="btn" type="submit">{I["msg"]}<span class="lbl">Text this request</span></button><button class="btn ghost" type="button" id="copy" style="color:var(--ink);border-color:rgba(11,46,122,.25)">{I["check"]}<span class="lbl">Copy it instead</span></button><a class="btn blue" href="{TEL}">{I["phone"]}<span class="lbl">Call</span></a></div>
<p class="note">Their site lists no email address, so requests go by text or phone. If texts don’t go through, please call.</p></form></div>
<div class="side"><div class="card" data-r><ul class="kv"><li><span class="pi">{I["phone"]}</span><div><b>Call</b><a class="bignum" href="{TEL}">{PHONE}</a></div></li><li><span class="pi">{I["pin"]}</span><div><b>Visit</b><a href="{DIR}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></div></li><li><span class="pi">{I["fb"]}</span><div><b>Facebook</b><a href="{FB}" target="_blank" rel="noopener">WilfordPropaneGas</a></div></li></ul>
<h3 style="font-size:24px;margin:28px 0 6px">Hours</h3><p style="margin:0 0 6px">{STATUS}</p><table class="hours"><caption class="sr">Hours (Eastern Time)</caption><tbody>{hours}</tbody></table><p style="font-size:13.5px;color:var(--pm);margin:12px 0 0">Eastern Time. 24-hour emergency on-call service for customers.</p></div>
<div class="map" data-r><iframe src="{MAPEMBED}" title="Map: Wilford Propane Gas, 706 Kingsley Ave, Orange Park" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p style="margin:0" data-r><a class="btn blue" href="{DIR}" target="_blank" rel="noopener">{I["dir"]}<span class="lbl">Get directions</span></a></p>
<p style="margin:0;color:var(--pm);font-size:14.5px" data-r>Wheelchair-accessible entrance and parking lot (per Google).</p></div></div></section>
<section class="sec tight"><div class="wrap" style="text-align:center"><p class="kicker">Proudly serving</p><h2 class="split-h" style="font-size:clamp(30px,3.6vw,48px)">North Florida, <em>from Orange Park</em></h2><ul class="areas" aria-label="Service areas">{"".join(f"<li>{I['pin']}{a}</li>" for a in AREAS)}</ul></div></section>'''
nf=f'''<section class="phero" style="min-height:80vh;display:flex;align-items:center"><div class="wrap" style="display:block;text-align:center"><p class="kicker" style="justify-content:center">404</p><h1>That pilot <em>went out.</em></h1><p class="lead" style="margin:18px auto 30px">The page you’re looking for isn’t here.</p><div class="ctas" style="justify-content:center"><a class="btn" href="index.html">{I["arrow"]}<span class="lbl">Back home</span></a>{btn_call("ghost")}</div></div></section>'''
LD0=biz()
PAGES=[
 ('index.html','Wilford Propane Gas | Family-Owned Propane in Orange Park, FL Since 1957','Family-owned propane company in Orange Park, FL since 1957: residential and commercial delivery, 24-hour emergency service, showroom and cylinder fill station. Serving Jacksonville and North Florida.',home,[LD0,reviews_ld()]),
 ('propane.html','Propane Services: Delivery, Tanks & Service | Wilford Propane Gas','Residential and commercial propane delivery (will-call or keep-full), tank rental or purchase, 24-hour emergency on-call service, an in-house service department, new construction, portable fills and easy switching.',propane,[LD0,crumbs_ld('Services','propane.html')]),
 ('products.html','Propane Products: Rinnai, Fireplaces, Big Green Egg & Traeger | Wilford Propane','Rinnai tankless and standard water heaters, propane stoves, dryers and generators, White Mountain Hearth and Breckenridge fireplaces, Big Green Egg, Traeger, Broilmaster and Blaze grills, outdoor kitchens, chimineas and pool heaters.',products,[LD0,crumbs_ld('Products','products.html')]),
 ('showroom.html','Showroom & Fill Station | Wilford Propane Gas, Orange Park FL','Live-burn fireplace showroom with hands-on demonstrations and a full-service cylinder filling, recertification and repair station at 706 Kingsley Ave, Orange Park.',showroom,[LD0,crumbs_ld('Showroom','showroom.html')]),
 ('about.html','Our Family Since 1957 | Wilford Propane Gas','Founded by Ray Wilford in 1957, carried on by Douglas Wilford and now the third generation. 2019 Best of Clay. Google reviews from Wilford Propane customers.',about,[LD0,reviews_ld(),crumbs_ld('Our Family','about.html')]),
 ('faq.html','Propane FAQ | Wilford Propane Gas, Orange Park FL','Answers about switching propane companies, tank rental, delivery, emergency service, cylinder recertification, new construction and propane basics.',faqp,[LD0,faq_ld(FAQ_BIZ+FAQ_PROPANE),crumbs_ld('FAQ','faq.html')]),
 ('contact.html','Contact & Delivery Requests | Wilford Propane Gas','Call (904) 264-2311 or send a pre-filled delivery or service request by text. 706 Kingsley Ave, Orange Park, FL 32073. Open Monday to Friday 8 AM to 5 PM.',contact,[LD0,crumbs_ld('Contact','contact.html')]),
]
for f,t,dsc,b,ld in PAGES: (OUT/f).write_text(page(f,t,dsc,b,ld))
p404=page('404.html','Page not found | Wilford Propane Gas','Page not found.',nf,[])
p404=re.sub(r'(href|src|srcset)="(?!https?:|tel:|sms:|mailto:|#|/)',lambda m:f'{m.group(1)}="/{REPO}/',p404)
p404=re.sub(r',\s*assets/',f', /{REPO}/assets/',p404)
p404=p404.replace('<meta name="robots" content="index,follow">','<meta name="robots" content="noindex">')
(OUT/'404.html').write_text(p404)
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if f=="index.html" else f}</loc><lastmod>2026-11-30</lastmod></url>' for f,*_ in PAGES)+'</urlset>\n')
(OUT/'llms.txt').write_text(f'''# Wilford Propane Gas

> Wilford Propane Gas is a family-owned propane retailer in Orange Park, Florida, founded in 1957 by Ray Wilford, carried on by his son Douglas Wilford and now run with the third generation of the family. Residential and commercial propane delivery, 24-hour emergency on-call service for customers, an in-house service department, a showroom with live-burn fireplace displays, and a full-service cylinder filling and repair station. This is a design preview by RGWebD, not the company's official website ({SITE_OLD}).

## Key facts
- Address: {ADDR}
- Phone: {PHONE} (no public email listed)
- Hours (Eastern): Monday–Friday 8 AM–5 PM; closed Saturday and Sunday. 24-hour emergency on-call service for all customers, commercial and residential.
- Service areas (from their site title): {", ".join(AREAS)}
- Tagline: "{TAGLINE}"
- Delivery: will-call or keep-full (automatically scheduled, monitored routes); commercial customers on scheduled routes. Rent or own your tank, buried or above ground; rented tanks get upkeep, repairs and replacement for the life of service.
- Service department: qualified technicians, can service any gas appliance, never subs out work.
- Fill station: portable cylinders, RVs and commercial vehicles filled by weight on site; cylinder recertification (required 12 years after manufacture), valve replacement and repairs; custom hose assemblies.
- Products (from wilfordpropane.net/products.html), in the showroom and available for quick ordering:
  - Appliances: Rinnai tankless water heaters ("{RINNAI_CLAIM}"; Rinnai certified technicians; unlimited hot water, up to 40% less energy, no standing pilot light, interior or exterior models); standard 50-gallon propane water heaters; propane stoves; propane clothes dryers; back-up power generators (250-gal tank ≈ 5 days on a 7 kW standby generator, 500-gal underground ≈ 11 days).
  - Fireplaces: direct-vent gas fireplace inserts; White Mountain Hearth fireplaces, stoves (ceramic fiber gas log sets) and propane log sets; Breckenridge propane fireplaces; fire glass burners. Display models in Orange Park.
  - Grills: Big Green Egg ("{BGE_CLAIM}"; smoker, grill and oven); Traeger wood pellet grills from the Lil Tex to built-in models, plus Traeger Commercial Grills; Broilmaster; Blaze.
  - Outdoors: outdoor kitchens with Creative Design Space; gas chiminea (grape-leaf cast aluminum, cast iron burner, gas logs, safety screen, removable lid, Piezo igniter, 27,000–32,000 BTU/LP); pool and spa heaters; custom hose assemblies and a full line of accessories.
- Portable propane: tanks guaranteed full, filled by weight on site while you wait; useful for camping, portable grills, generators, lanterns and heaters.
- Switching: customers can switch at any time; Wilford will contact the current company and cancel existing service.
- Recognition: 2019 Best of Clay (Clay Today).
- Accessibility: wheelchair-accessible entrance and parking lot.
- Facebook: {FB}

## Pages
- [Home]({BASE}) · [Services]({BASE}propane.html) · [Products]({BASE}products.html) · [Showroom & fill station]({BASE}showroom.html) · [Our family & reviews]({BASE}about.html) · [FAQ]({BASE}faq.html) · [Contact & requests]({BASE}contact.html)
''')
(OUT/'.nojekyll').write_text('')
(OUT/'README.md').write_text(f'# Wilford Propane Gas — website design preview (RGWebD)\n\nNot the official site ({SITE_OLD}). Static site generated by `_generator/build.py`. Live: {BASE}\n')
gd=OUT/'_generator'; gd.mkdir(exist_ok=True)
for f in ['build.py','data.py','icons.py']: shutil.copy(GEN/f,gd/f)
if (GEN/'qa.py').exists(): shutil.copy(GEN/'qa.py',gd/'qa.py')
shutil.copytree(GEN/'src',gd/'src')
print('built',[p[0] for p in PAGES])
