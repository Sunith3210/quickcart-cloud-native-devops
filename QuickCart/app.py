import os, socket
from flask import Flask, render_template_string, jsonify, abort

app = Flask(__name__)

# ---------- Settings (developers change these for a release) ----------
VERSION   = os.getenv("APP_VERSION", "1.0")
HEADLINE  = "Festival Sale is live! 🎉"

# ---------- Product catalog: one entry = one page (/mobiles, /tablets, ...) ----------
CATALOG = {
    "mobiles": {
        "title": "Mobiles", "icon": "📱",
        "products": [
            {"name": "Galaxy Nova 5G",   "detail": "8 GB · 128 GB", "price": 18999},
            {"name": "Pixel Lite",       "detail": "8 GB · 256 GB", "price": 32999},
            {"name": "Redmi Spark",      "detail": "6 GB · 128 GB", "price": 11499},
            {"name": "iPhone Mini SE",   "detail": "128 GB",        "price": 49900},
        ],
    },
    "tablets": {
        "title": "Tablets", "icon": "📲",
        "products": [
            {"name": "iPad Air 11",      "detail": "Wi-Fi · 128 GB",  "price": 59900},
            {"name": "Galaxy Tab S9 FE", "detail": "Wi-Fi · 128 GB",  "price": 36999},
            {"name": "Lenovo Tab M11",   "detail": "LTE · 128 GB",    "price": 17999},
            {"name": "Redmi Pad Pro",    "detail": "Wi-Fi · 256 GB",  "price": 24999},
        ],
    },
    "laptops": {
        "title": "Laptops", "icon": "💻",
        "products": [
            {"name": "ThinkBook 14",     "detail": "i5 · 16 GB · 512 GB", "price": 58990},
            {"name": "MacBook Air M3",   "detail": "8 GB · 256 GB",       "price": 99900},
            {"name": "Vivobook 15",      "detail": "Ryzen 5 · 16 GB",     "price": 46990},
            {"name": "Inspiron 14",      "detail": "i3 · 8 GB · 512 GB",  "price": 38990},
        ],
    },
    "accessories": {
        "title": "Accessories", "icon": "🎧",
        "products": [
            {"name": "Wireless Earbuds", "detail": "40 hr battery",  "price": 1999},
            {"name": "Power Bank",       "detail": "20000 mAh",      "price": 1499},
            {"name": "Smart Watch",      "detail": "AMOLED display", "price": 3499},
            {"name": "65W Fast Charger", "detail": "USB-C",          "price": 1299},
        ],
    },
}

# ---------- One HTML template for all pages ----------
PAGE = r"""{% macro device(kind, uid, color='#7388b7') -%}
<svg class="device device-{{ kind }}" viewBox="0 0 480 360" role="img" aria-label="{{ kind }} concept illustration" xmlns="http://www.w3.org/2000/svg">
<defs>
 <linearGradient id="metal-{{ uid }}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f0f2f7"/><stop offset=".45" stop-color="{{ color }}"/><stop offset="1" stop-color="#252a36"/></linearGradient>
 <linearGradient id="screen-{{ uid }}" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#090d24"/><stop offset=".45" stop-color="{{ color }}"/><stop offset="1" stop-color="#e5edf9"/></linearGradient>
 <radialGradient id="glow-{{ uid }}"><stop stop-color="#ffffff" stop-opacity=".8"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="240" cy="321" rx="145" ry="17" fill="#10182a" opacity=".12"/>
{% if kind == 'mobiles' %}
<g transform="translate(50 10) rotate(-13 170 165)"><rect x="96" y="21" width="145" height="286" rx="29" fill="url(#metal-{{ uid }})" stroke="#ffffff" stroke-opacity=".5" stroke-width="2"/><rect x="108" y="35" width="79" height="85" rx="19" fill="{{ color }}" stroke="#ffffff" stroke-opacity=".5"/>{% for x,y in [(130,57),(164,88),(130,101)] %}<circle cx="{{ x }}" cy="{{ y }}" r="15" fill="#343945" stroke="#bbc3d0" stroke-width="2"/><circle cx="{{ x }}" cy="{{ y }}" r="10" fill="#101321"/><circle cx="{{ x-3 }}" cy="{{ y-3 }}" r="3" fill="#869bbc" opacity=".8"/>{% endfor %}<circle cx="165" cy="54" r="6" fill="#f8eed9"/></g>
<g transform="translate(26 2) rotate(10 290 172)"><rect x="209" y="30" width="145" height="286" rx="29" fill="url(#metal-{{ uid }})"/><rect x="214" y="35" width="135" height="276" rx="25" fill="#10121a"/><rect x="219" y="40" width="125" height="266" rx="21" fill="url(#screen-{{ uid }})"/><path d="M219 249 Q270 120 344 170 V306 H219Z" fill="#131d45" opacity=".5"/><path d="M219 150 Q295 42 344 96 V40 H219Z" fill="#e8ecff" opacity=".45"/><circle cx="287" cy="205" r="66" fill="url(#glow-{{ uid }})" opacity=".7"/><rect x="258" y="48" width="49" height="12" rx="6" fill="#0b0d16"/><rect x="260" y="296" width="43" height="3" rx="1.5" fill="#fff" opacity=".7"/></g>
{% elif kind == 'tablets' %}
<g transform="rotate(-10 215 175)"><rect x="90" y="36" width="247" height="282" rx="20" fill="url(#metal-{{ uid }})"/><circle cx="111" cy="57" r="9" fill="#161a27"/></g><g transform="rotate(8 257 180)"><rect x="141" y="35" width="247" height="282" rx="20" fill="#4d5360"/><rect x="148" y="42" width="233" height="268" rx="15" fill="#0a0b10"/><rect x="156" y="50" width="217" height="252" rx="9" fill="url(#screen-{{ uid }})"/><path d="M156 245 Q225 70 373 170 V302 H156Z" fill="#172751" opacity=".5"/><circle cx="269" cy="155" r="95" fill="url(#glow-{{ uid }})"/></g><rect x="400" y="75" width="8" height="211" rx="4" fill="#f2f3f6" stroke="#bfc4ce" transform="rotate(8 400 75)"/>
{% elif kind == 'laptops' %}
<rect x="74" y="44" width="332" height="230" rx="14" fill="url(#metal-{{ uid }})"/><rect x="80" y="50" width="320" height="218" rx="10" fill="#080b13"/><rect x="89" y="59" width="302" height="200" rx="6" fill="url(#screen-{{ uid }})"/><path d="M89 230 Q215 10 391 155 V259 H89Z" fill="#1f2c59" opacity=".55"/><ellipse cx="250" cy="125" rx="120" ry="85" fill="url(#glow-{{ uid }})"/><circle cx="240" cy="55" r="2" fill="#777"/><path d="M75 274 H405 L450 301 Q449 307 434 309 H46 Q31 307 30 301Z" fill="url(#metal-{{ uid }})"/><path d="M193 274 H287 L282 283 H198Z" fill="#7b818e"/>
{% else %}
{% if 'watch' in uid %}<rect x="210" y="19" width="61" height="322" rx="28" fill="url(#metal-{{ uid }})"/><rect x="159" y="108" width="162" height="149" rx="41" fill="url(#metal-{{ uid }})"/><rect x="167" y="116" width="146" height="133" rx="34" fill="#111523"/><circle cx="240" cy="182" r="47" fill="none" stroke="{{ color }}" stroke-width="8"/><path d="M240 146 V182 L266 197" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
{% elif 'power' in uid or 'charger' in uid %}<g transform="rotate(-10 240 180)"><rect x="155" y="55" width="170" height="244" rx="28" fill="url(#metal-{{ uid }})"/><rect x="168" y="70" width="144" height="211" rx="20" fill="#fff" opacity=".13"/><rect x="206" y="79" width="68" height="12" rx="5" fill="#151924"/><path d="M247 126 L211 191 H241 L232 233 L275 165 H245Z" fill="#fff" opacity=".85"/></g>
{% else %}<rect x="124" y="159" width="232" height="144" rx="50" fill="url(#metal-{{ uid }})"/><rect x="132" y="166" width="216" height="58" rx="30" fill="#f2f4f8" opacity=".4"/><path d="M137 225 H343" stroke="#fff" opacity=".7"/><circle cx="240" cy="253" r="4" fill="#80e7bc"/>{% for x,rot in [(176,-12),(302,12)] %}<g transform="translate({{ x }} 68) rotate({{ rot }})"><rect x="-19" y="29" width="27" height="98" rx="13" fill="#e9edf4" stroke="#c3cad7"/><ellipse cx="0" cy="27" rx="36" ry="30" fill="#f6f7f9" stroke="#c8cfda"/><ellipse cx="-13" cy="26" rx="12" ry="9" fill="#363b46"/></g>{% endfor %}{% endif %}
{% endif %}
</svg>
{%- endmacro %}
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f5f5f7"><title>{{ title }} · QuickCart</title>
<style>
:root{--ink:#111217;--muted:#62656e;--blue:#0066cc;--canvas:#f5f5f7;--line:#dedfe4;--radius:32px}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--canvas);color:var(--ink);font:16px/1.5 -apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;-webkit-font-smoothing:antialiased}a{color:inherit;text-decoration:none}button,input{font:inherit}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible{outline:3px solid #0076df;outline-offset:4px}button:disabled{cursor:default}header{position:sticky;top:0;z-index:20;background:rgba(250,250,252,.88);backdrop-filter:blur(20px);border-bottom:1px solid #0000000b}.nav{max-width:1320px;margin:auto;min-height:64px;display:flex;align-items:center;gap:28px;padding:12px 28px}.brand{font-size:22px;font-weight:800;letter-spacing:-1.2px;display:flex;align-items:center;gap:8px}.brand svg{width:29px;height:29px}.nav nav{display:flex;gap:23px;align-items:center;margin:auto;font-size:13px;color:#4f515b}.nav nav a{white-space:nowrap;padding:8px 0}.nav nav a:hover,.nav nav a.active{color:var(--blue)}.bag{border:0;background:none;display:flex;align-items:center;gap:7px;color:var(--ink);font-size:13px;font-weight:700;white-space:nowrap}.bag svg{width:23px;height:23px}.count{background:var(--ink);color:white;min-width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-size:11px}.announcement{text-align:center;background:white;color:var(--muted);padding:10px 16px;font-size:13px}.announcement strong{color:var(--blue)}.shell{max-width:1320px;margin:auto;padding:0 28px}.hero{position:relative;overflow:hidden;border-radius:var(--radius);background:radial-gradient(ellipse at 72% 60%,#283b61 0%,#111a31 37%,#090b13 78%);color:white;min-height:560px;margin:22px 0 38px;display:grid;grid-template-columns:1fr 1.13fr;align-items:center;padding:64px;isolation:isolate}.hero:before{content:'';position:absolute;inset:0;z-index:-1;background:radial-gradient(ellipse at 80% 35%,#c4d9ff28,transparent 55%)}.eyebrow{font-size:11px;text-transform:uppercase;letter-spacing:.21em;font-weight:800;color:#6e7582}.hero .eyebrow{color:#a9c3f0}.hero h1,.category-head h1,.notfound h1{font-size:clamp(48px,6.4vw,99px);line-height:.99;letter-spacing:-.075em;margin:20px 0 23px;font-weight:750}.hero h1 span{display:block;color:#aabfe2}.hero p{color:#c0c7d6;font-size:19px;max-width:440px;margin:0 0 28px}.actions{display:flex;flex-wrap:wrap;gap:12px}.pill{display:inline-flex;align-items:center;justify-content:center;gap:8px;border-radius:999px;padding:13px 23px;border:1px solid transparent;background:#0071e3;color:white;font-weight:650;font-size:14px;transition:transform .25s,background .25s}.pill:hover{background:#0077ed;transform:translateY(-2px)}.pill.secondary{background:transparent;color:inherit;border-color:currentColor}.pill.secondary:hover{background:#ffffff12}.hero-art{position:relative;min-width:0;animation:float 7s ease-in-out infinite;filter:drop-shadow(0 36px 36px #0008)}.hero-art .device{width:112%;margin-left:-6%;display:block}.hero-caption{font-size:12px;text-align:center;color:#b8c5de;letter-spacing:.12em;text-transform:uppercase}.section-heading{display:flex;align-items:end;justify-content:space-between;gap:18px;margin:44px 0 22px}.section-heading h2{font-size:clamp(29px,4vw,52px);line-height:1.06;letter-spacing:-.055em;margin:8px 0 0}.section-heading p{color:var(--muted);max-width:320px;margin:0}.category-grid,.product-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}.tile,.product{background:white;border-radius:26px;overflow:hidden;position:relative;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s;box-shadow:0 3px 18px #1d253008}.tile:hover,.product:hover{transform:translateY(-6px);box-shadow:0 18px 35px #14203913}.tile{padding:24px 22px 18px;display:flex;flex-direction:column;min-width:0}.tile h3,.product h3{letter-spacing:-.035em;font-size:23px;line-height:1.12;margin:8px 0}.tile .device{width:100%;height:auto;transition:transform .45s}.tile:hover .device,.product:hover .device{transform:scale(1.06)}.tile-bottom{display:flex;align-items:center;justify-content:space-between;margin-top:auto;color:var(--muted);font-size:13px}.arrow{background:var(--ink);color:white;border-radius:50%;width:32px;height:32px;display:grid;place-items:center;font-size:18px}.feature{margin:36px 0 45px;display:grid;grid-template-columns:1fr 1fr;gap:18px}.feature-panel{background:#e7edf8;border-radius:28px;padding:35px;min-height:230px;display:flex;align-items:center;overflow:hidden}.feature-panel:last-child{background:#e9e8ef}.feature-panel>div{flex:1}.feature-panel .device{width:48%;min-width:0}.feature-panel h2{letter-spacing:-.055em;font-size:clamp(24px,3vw,39px);line-height:1.1;margin:10px 0}.feature-panel a{color:var(--blue);font-weight:650;font-size:14px}.trust{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;padding:28px 0 50px;border-top:1px solid var(--line)}.trust div{padding:10px 0}.trust strong{display:block;font-size:17px}.trust span{color:var(--muted);font-size:14px}.crumb{font-size:13px;color:var(--muted);margin:28px 0 20px}.crumb a{color:var(--blue)}.category-head{border-radius:var(--radius);display:grid;grid-template-columns:1.2fr .8fr;align-items:center;padding:38px 54px;background:#e6ebf4;min-height:300px;overflow:hidden}.category-head h1{font-size:clamp(50px,7vw,90px);margin:14px 0}.category-head p{color:var(--muted);font-size:18px}.category-head .device{width:100%;max-height:290px}.search{border:1px solid #cccfd7;background:white;border-radius:999px;padding:11px 17px;width:min(100%,280px);font-size:14px}.product{padding:20px;display:flex;flex-direction:column}.product .device{width:100%;height:auto;background:#f4f5f8;border-radius:20px;transition:transform .45s}.product .pack{font-size:14px;color:var(--muted);min-height:25px}.price{font-weight:750;font-size:21px;margin:14px 0;letter-spacing:-.04em}.product .pill{width:100%;margin-top:auto}.product-grid{margin-bottom:48px}.empty-search{color:var(--muted);padding:20px 0 60px}.notfound{padding:90px 25px;text-align:center;background:white;border-radius:var(--radius);margin:30px 0}.notfound h1{font-size:clamp(40px,6vw,70px)}footer{background:#eaeaec;padding:32px 0;color:var(--muted);font-size:12px}footer .footer-row{display:flex;justify-content:space-between;flex-wrap:wrap;gap:15px}footer strong{color:var(--ink)}footer a{color:var(--blue)}.technical{margin-top:12px;border-top:1px solid #d1d3da;padding-top:13px;overflow-wrap:anywhere}.overlay{position:fixed;inset:0;background:#080c1b66;z-index:30;opacity:0;visibility:hidden;transition:opacity .25s,visibility .25s}.overlay.open{visibility:visible;opacity:1}.drawer{position:fixed;right:0;top:0;height:100%;width:min(430px,100%);background:white;z-index:31;transform:translateX(105%);visibility:hidden;transition:transform .35s cubic-bezier(.2,.7,.2,1),visibility .35s;padding:26px;display:flex;flex-direction:column;box-shadow:-20px 0 60px #0002}.drawer.open{transform:translateX(0);visibility:visible}.drawer-top{display:flex;justify-content:space-between;align-items:center}.drawer h2{font-size:30px;letter-spacing:-.05em}.close{border:0;background:#f0f1f4;width:38px;height:38px;border-radius:50%;font-size:24px}.cart-items{flex:1;overflow:auto}.cart-row{display:flex;gap:14px;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding:15px 0}.cart-row p{margin:0;color:var(--muted);font-size:13px}.remove{border:0;background:none;color:var(--blue);font-size:12px}.total{display:flex;justify-content:space-between;font-size:21px;font-weight:700;padding:15px 0}.demo-note{font-size:13px;color:var(--muted);background:#f3f4f6;padding:12px;border-radius:12px}.toast{position:fixed;bottom:24px;left:50%;transform:translate(-50%,20px);opacity:0;pointer-events:none;transition:transform .25s,opacity .25s;background:#111217;color:white;border-radius:999px;padding:12px 21px;z-index:40;white-space:nowrap;font-size:14px}.toast.show{transform:translate(-50%,0);opacity:1}.reveal{animation:appear .7s both}.reveal:nth-child(2){animation-delay:.08s}.reveal:nth-child(3){animation-delay:.16s}.reveal:nth-child(4){animation-delay:.24s}@keyframes appear{from{opacity:0;transform:translateY(17px)}to{opacity:1;transform:translateY(0)}}@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}[hidden]{display:none!important}
@media(max-width:900px){.nav{gap:12px;flex-wrap:wrap}.nav nav{order:3;flex-basis:100%;overflow:auto;justify-content:center;gap:20px}.bag{margin-left:auto}.hero{padding:38px;min-height:460px}.category-grid,.product-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.feature-panel{padding:24px}.category-head{padding:28px}.section-heading{align-items:start;flex-wrap:wrap}}@media(max-width:600px){.shell{padding:0 16px}.nav{padding:10px 16px}.nav nav{justify-content:flex-start}.hero{grid-template-columns:1fr;padding:32px 23px 12px;min-height:auto;margin-top:15px;border-radius:24px}.hero h1{font-size:57px}.hero p{font-size:16px}.hero-art .device{width:100%;margin:0}.hero-caption{margin-bottom:18px}.category-grid,.product-grid{gap:11px}.tile,.product{border-radius:20px;padding:14px}.tile h3,.product h3{font-size:19px}.product .pill{padding:10px 12px;font-size:12px}.feature{grid-template-columns:1fr}.trust{grid-template-columns:1fr;gap:0}.category-head{grid-template-columns:1fr;padding:26px 22px 8px;border-radius:24px}.category-head .device{max-height:220px}.section-heading h2{font-size:34px}.toast{max-width:95%;white-space:normal;text-align:center}}@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style></head><body>
<header><div class="nav"><a href="/" class="brand"><svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="9" fill="#111217"/><path d="M19 6l-9 12h7l-3 8 10-13h-7z" fill="white"/></svg>QuickCart<span style="color:#0071e3">.</span></a><nav aria-label="Main navigation"><a href="/" class="{{ 'active' if active == 'home' else '' }}">Store</a>{% for key,c in catalog.items() %}<a href="/{{ key }}" class="{{ 'active' if active == key else '' }}">{{ c.title }}</a>{% endfor %}</nav><button class="bag" id="bag" type="button" aria-label="Open shopping bag" aria-controls="cart" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 8h16l1 13H3L4 8Z"/><path d="M8 9V6a4 4 0 0 1 8 0v3"/></svg>Bag <span class="count" id="count">0</span></button></div></header>
<div class="announcement"><strong>{{ headline }}</strong> &nbsp; · &nbsp; Discover the QuickCart collection</div>
<main class="shell" id="main">
{% set colors=['#7898d1','#c6a8be','#93b9ae','#afaa98'] %}
{% if page == 'home' %}
<section class="hero"><div class="reveal"><div class="eyebrow">QuickCart / The technology collection</div><h1>Beyond <span>ordinary.</span></h1><p>Discover beautifully designed technology for everything you do. A new way to explore your everyday essentials.</p><div class="actions"><a class="pill" href="/mobiles">Explore phones <span aria-hidden="true">→</span></a><a class="pill secondary" href="#categories">Shop the collection</a></div></div><div class="hero-art">{{ device('mobiles','hero','#7795cf') }}<div class="hero-caption">Concept imagery · The mobile collection</div></div></section>
<section id="categories"><div class="section-heading"><div><div class="eyebrow">Find your next favorite</div><h2>Designed for your life.</h2></div><p>Explore four collections, from pocket-sized power to your daily workspace.</p></div><div class="category-grid">{% for key,c in catalog.items() %}<a class="tile reveal" href="/{{ key }}"><div class="eyebrow">Collection 0{{ loop.index }}</div><h3>{{ c.title }}</h3>{{ device(key,'category-'~key,colors[loop.index0 % 4]) }}<div class="tile-bottom"><span>{{ c.products|length }} products</span><span class="arrow" aria-hidden="true">→</span></div></a>{% endfor %}</div></section>
<div class="feature"><article class="feature-panel"><div><div class="eyebrow">Work smarter</div><h2>Power to create.</h2><a href="/laptops">Explore laptops →</a></div>{{ device('laptops','feature-laptop','#879bc0') }}</article><article class="feature-panel"><div><div class="eyebrow">Make it yours</div><h2>Small things. Big difference.</h2><a href="/accessories">Explore accessories →</a></div>{{ device('accessories','feature-accessories','#a0a7c5') }}</article></div>
<div class="trust"><div><strong>Four curated collections</strong><span>Phones, tablets, laptops and essentials.</span></div><div><strong>Explore at your own pace</strong><span>Search products and save them to your bag.</span></div><div><strong>Built as a DevOps demo</strong><span>Flask storefront with live health and catalog APIs.</span></div></div>
{% elif page == 'category' %}
<div class="crumb"><a href="/">Store</a> / {{ category.title }}</div><section class="category-head"><div><div class="eyebrow">QuickCart collection</div><h1>{{ category.title }}.</h1><p>Discover your next upgrade. Find the right fit for your everyday.</p></div>{{ device(active,'collection-'~active,'#91a9ce') }}</section><section><div class="section-heading"><div><div class="eyebrow">Explore the collection</div><h2>All {{ category.title|lower }}</h2></div><input id="search" class="search" type="search" placeholder="Search products…" aria-label="Search products"></div><div class="product-grid" id="products">{% for p in category.products %}<article class="product reveal" data-search="{{ (p.name ~ ' ' ~ p.detail)|lower }}">{{ device(active,'product-'~loop.index~'-'~p.name|lower|replace(' ','-'),colors[loop.index0 % 4]) }}<h3>{{ p.name }}</h3><div class="pack">{{ p.detail }}</div><div class="price">₹{{ '{:,}'.format(p.price) }}</div><button class="pill add" type="button" data-name="{{ p.name }}" data-price="{{ p.price }}">Add to bag <span aria-hidden="true">+</span></button></article>{% endfor %}</div><p class="empty-search" id="empty-search" hidden>No products match your search.</p></section>
{% else %}<section class="notfound"><div class="eyebrow">Error 404</div><h1>Lost in the store?</h1><p>This page doesn't exist. Explore the collection instead.</p><a class="pill" href="/">Back to the store →</a></section>{% endif %}
</main><footer><div class="shell"><div class="footer-row"><strong>QuickCart. Technology, thoughtfully presented.</strong><span>Illustrative product renders · Demo storefront, not a live shop</span></div><div class="technical">QuickCart v{{ version }} · Served by pod <b>{{ host }}</b> · <a href="/health">Health</a> · <a href="/api/products">Products API</a></div></div></footer>
<div class="overlay" id="overlay"></div><aside class="drawer" id="cart" role="dialog" aria-modal="true" aria-labelledby="bag-title" inert><div class="drawer-top"><h2 id="bag-title">Your bag.</h2><button class="close" id="close" type="button" aria-label="Close shopping bag">×</button></div><div class="cart-items" id="cart-items"></div><div class="total"><span>Subtotal</span><span id="total">₹0</span></div><p class="demo-note">This is a demo shopping bag saved in your browser. No payment or order is submitted.</p></aside><div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
(()=>{const $=id=>document.getElementById(id),key='quickcart-demo-bag-v1';let items=[];try{const x=JSON.parse(localStorage.getItem(key)||'[]');if(Array.isArray(x))items=x.filter(i=>typeof i.name==='string'&&Number.isFinite(i.price)&&i.price>=0&&Number.isSafeInteger(i.qty)&&i.qty>0&&i.qty<=99)}catch(e){}const money=n=>'₹'+n.toLocaleString('en-IN');function render(){const list=$('cart-items');list.replaceChildren();if(!items.length){const p=document.createElement('p');p.textContent='Your bag is empty. Explore the collection to add something you love.';list.append(p)}items.forEach((item,index)=>{const row=document.createElement('div');row.className='cart-row';const left=document.createElement('div'),name=document.createElement('strong'),detail=document.createElement('p');name.textContent=item.name;detail.textContent=money(item.price)+' × '+item.qty;left.append(name,detail);const b=document.createElement('button');b.className='remove';b.type='button';b.textContent='Remove';b.addEventListener('click',()=>{items[index].qty--;if(!items[index].qty)items.splice(index,1);save();});row.append(left,b);list.append(row)});$('count').textContent=items.reduce((s,i)=>s+i.qty,0);$('total').textContent=money(items.reduce((s,i)=>s+i.price*i.qty,0))}function save(){try{localStorage.setItem(key,JSON.stringify(items))}catch(e){}render()}let timer;function notify(text){$('toast').textContent=text;$('toast').classList.add('show');clearTimeout(timer);timer=setTimeout(()=>$('toast').classList.remove('show'),2200)}document.querySelectorAll('.add').forEach(b=>b.addEventListener('click',()=>{const name=b.dataset.name,price=Number(b.dataset.price),i=items.find(v=>v.name===name);if(i){if(i.qty>=99){notify('Maximum quantity reached');return}i.qty++}else items.push({name,price,qty:1});save();notify(name+' added to your bag')}));function openBag(open){$('overlay').classList.toggle('open',open);$('cart').classList.toggle('open',open);$('cart').inert=!open;$('bag').setAttribute('aria-expanded',String(open));document.querySelector('header').inert=open;$('main').inert=open;document.querySelector('footer').inert=open;document.body.style.overflow=open?'hidden':'';(open?$('close'):$('bag')).focus()}$('bag').addEventListener('click',()=>openBag(true));$('close').addEventListener('click',()=>openBag(false));$('overlay').addEventListener('click',()=>openBag(false));document.addEventListener('keydown',e=>{if(!$('cart').classList.contains('open'))return;if(e.key==='Escape')openBag(false);if(e.key==='Tab'){const f=[...$('cart').querySelectorAll('button:not([disabled])')];if(e.shiftKey&&document.activeElement===f[0]){e.preventDefault();f.at(-1).focus()}else if(!e.shiftKey&&document.activeElement===f.at(-1)){e.preventDefault();f[0].focus()}}});const search=$('search');if(search)search.addEventListener('input',()=>{let n=0;document.querySelectorAll('.product').forEach(p=>{p.hidden=!p.dataset.search.includes(search.value.trim().toLowerCase());if(!p.hidden)n++});$('empty-search').hidden=n!==0});render()})();
</script></body></html>
"""


def render(page, title, active="", category=None):
    return render_template_string(
        PAGE, page=page, title=title, active=active, category=category,
        catalog=CATALOG, headline=HEADLINE, version=VERSION,
        host=socket.gethostname(),
    )


# ---------- Web pages ----------
@app.get("/")
def home():
    return render("home", "Home", active="home")


@app.get("/<category>")
def category_page(category):
    if category not in CATALOG:
        abort(404)
    c = CATALOG[category]
    return render("category", c["title"], active=category, category=c)


@app.errorhandler(404)
def not_found(error):
    return render("notfound", "Not found"), 404


# ---------- JSON API (used later by other services / testing) ----------
@app.get("/api/products")
def api_all_products():
    return jsonify({key: c["products"] for key, c in CATALOG.items()})


@app.get("/api/products/<category>")
def api_category_products(category):
    if category not in CATALOG:
        return jsonify({"error": f"unknown category '{category}'"}), 404
    return jsonify(CATALOG[category]["products"])


# ---------- Health check (CI tests + Kubernetes probes) ----------
@app.get("/health")
def health():
    return {"status": "healthy", "version": VERSION}