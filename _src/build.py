# -*- coding: utf-8 -*-
"""Собирает 5 сайтов: python _src/build.py (из папки aktobe-pages).
Каждый сайт — свой шаблон _src/<slug>.html; общие куски вставляются по меткам {{COMMON_CSS}}, {{DEMO}}, {{FAB}}, {{CALC_JS}}, {{QR}}."""
import os, re, io, json, urllib.request, segno

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_src")
EXTRA = {  # дополнительные фото (Unsplash)
 "real-01-kofeynya": {"p1": "photo-1461023058943-07fcbe16d735", "p2": "photo-1578985545062-69928b1d9587", "p3": "photo-1554118811-1e0d58224f24"},
 "real-02-chocolate-royal": {"p1": "photo-1516975080664-ed2fc6a32937", "p2": "photo-1519699047748-de8e457a634e"},
 "real-03-dinastiya": {"p1": "photo-1610992015732-2449b76344bc", "p2": "photo-1519014816548-bf5fe059798b"},

 "real-05-zhansen": {"p1": "photo-1606811841689-23dfddce3e95", "p2": "photo-1609840114035-3c981b782dfe"},
}

COMMON_CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}body{margin:0;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img{max-width:100%;display:block}a{color:inherit}button{font:inherit}
.demo{position:relative;z-index:70;background:#111;color:#eee;font:500 12.5px/1.4 system-ui,sans-serif;text-align:center;padding:8px 12px}.demo a{color:#fff;font-weight:700}
.fab{position:fixed;right:18px;bottom:18px;z-index:60;width:58px;height:58px;border-radius:50%;background:#25D366;display:grid;place-items:center;box-shadow:0 10px 24px -10px rgba(0,0,0,.45)}
.fab svg{width:30px;height:30px;fill:#fff}
html.js .rv{opacity:0;transform:translateY(28px);transition:opacity .8s,transform .8s cubic-bezier(.2,.8,.2,1)}html.js .rv.in{opacity:1;transform:none}
@media(max-width:900px){.fab{bottom:86px}}
::selection{background:var(--sel);color:var(--self)}:focus-visible{outline:2px solid var(--sel);outline-offset:3px}html{accent-color:var(--sel);caret-color:var(--sel)}
.ic{width:1.05em;height:1.05em;vertical-align:-.15em;margin-right:.45em;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html.js .rv{opacity:1;transform:none}}
"""
FAB = '<a class="fab" href="https://wa.me/{WA}" target="_blank" aria-label="WhatsApp"><svg viewBox="0 0 24 24"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.6 2.2 13.8 2.2 12 2.2 6.6 6.6 2.2 12 2.2S21.8 6.6 21.8 12 17.4 21.8 12 21.8zM12 0C5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12S18.6 0 12 0z"/></svg></a>'
CALC_JS = r"""<script>
document.documentElement.classList.add('js');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
setTimeout(function(){document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})},2500);
</script>
<script>(function(){
var D=JSON.parse(document.getElementById('cData').textContent);
var box=document.getElementById('cOpts');if(!box)return;
var tot=document.getElementById('cTot'),list=document.getElementById('cList'),tw=document.getElementById('cTimes');
var fmt=function(n){return n.toLocaleString('ru-RU').replace(/ |,/g,' ')+' ₸'};
var sel=[],lines=[],time='';
box.innerHTML=D.items.map(function(it,i){return '<button type="button" class="chip" data-i="'+i+'"><span>'+it[0]+'</span><small>'+(it[1]?fmt(it[1]):'бесплатно')+'</small></button>'}).join('');
box.addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;var i=+b.dataset.i,k=sel.indexOf(i);if(k<0)sel.push(i);else sel.splice(k,1);b.classList.toggle('on');calc()});
if(tw&&D.times){tw.innerHTML=D.times.map(function(t){return '<button type="button" class="slot">'+t+'</button>'}).join('');
 tw.addEventListener('click',function(e){var b=e.target.closest('.slot');if(!b)return;time=b.textContent;tw.querySelectorAll('.slot').forEach(function(x){x.classList.toggle('on',x===b)})})}
function calc(){lines=sel.map(function(i){return D.items[i]});var s=lines.reduce(function(a,l){return a+l[1]},0);
 tot.textContent=fmt(s);if(list)list.innerHTML=lines.length?lines.map(function(l){return '<li><span>'+l[0]+'</span><b>'+(l[1]?fmt(l[1]):'0 ₸')+'</b></li>'}).join(''):'<li><span>'+(D.empty||'Пока ничего не выбрано')+'</span></li>'}
var ds=document.getElementById('cDay'),days=['Сегодня','Завтра'],wd=['вс','пн','вт','ср','чт','пт','сб'];
for(var k=2;k<7;k++){var d=new Date();d.setDate(d.getDate()+k);days.push(wd[d.getDay()]+', '+d.getDate()+'.'+String(d.getMonth()+1).padStart(2,'0'))}
ds.innerHTML=days.map(function(x){return '<option>'+x+'</option>'}).join('');
document.getElementById('cSend').onclick=function(){var n=document.getElementById('cName').value.trim();
 var t='Здравствуйте! Пишу с сайта «'+D.name+'».'+(n?'\nМеня зовут '+n+'.':'')+'\n'+(lines.length?D.ask+':\n'+lines.map(function(l){return '— '+l[0]}).join('\n')+'\nПо сайту: '+tot.textContent:D.fallback)+'\nКогда: '+ds.value+(time?', '+time:'');
 window.open('https://wa.me/'+D.wa+'?text='+encodeURIComponent(t),'_blank')};
calc();})();</script>"""

def qr_block(url):
    src = open(os.path.join(ROOT, "..", "макеты", "02-mr-barber", "index.html"), encoding="utf-8").read()
    blk = src[src.index("<!--phone-qr-->"):src.index("<!--/phone-qr-->") + 16]
    old_svg = re.search(r'<svg class="pq-code".*?</svg>', blk, re.S).group(0)
    b = io.BytesIO(); segno.make(url, error="m").save(b, kind="svg", scale=4, dark="#111", light="#fff", xmldecl=False)
    svg = b.getvalue().decode().replace("<svg ", '<svg class="pq-code" ', 1)
    return blk.replace(old_svg, svg).replace("https://scroll94.github.io/02-mr-barber/", url).replace("scroll94.github.io/02-mr-barber/", url[8:])

def get(slug, key, pid, w=1400):
    p = os.path.join(ROOT, slug, "img", key + ".jpg")
    if os.path.exists(p) and os.path.getsize(p) > 5000: return
    try:
        r = urllib.request.Request(f"https://images.unsplash.com/{pid}?w={w}&q=75&auto=format&fit=crop", headers={"User-Agent": "Mozilla/5.0"})
        open(p, "wb").write(urllib.request.urlopen(r, timeout=30).read())
    except Exception as e:
        print("  нет фото", slug, key, e)

for f in sorted(os.listdir(SRC)):
    if not f.endswith(".html"): continue
    slug = f[:-5]
    for k, v in EXTRA.get(slug, {}).items(): get(slug, k, v)
    h = open(os.path.join(SRC, f), encoding="utf-8").read()
    wa = re.search(r'"wa":\s*"(\d+)"', h).group(1)
    url = f"https://scroll94.github.io/aktobe/{slug}/"
    h = (h.replace("{{ZV}}", open(os.path.join(SRC, "zv.css"), encoding="utf-8").read()).replace("{{COMMON_CSS}}", COMMON_CSS).replace("{{FAB}}", FAB.replace("{WA}", wa))
          .replace("{{CALC_JS}}", CALC_JS).replace("{{QR}}", qr_block(url))
          .replace("{{DEMO}}", '<div class="demo">Сайт-пример от веб-студии ESPADA. Цены условные, отзывы настоящие (Google Карты) — <a href="https://scroll94.github.io/ESPADA.WEB/" target="_blank">ESPADA</a></div>'))
    IC={"📍 ":'<svg class="ic" viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
        "🕘 ":'<svg class="ic" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
        "📞 ":'<svg class="ic" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'}
    head, sep, tail = h.partition("<!--phone-qr-->")
    for k, v in IC.items(): head = head.replace(k, v)
    head = re.sub("[\U0001F300-\U0001FAFF\u2600-\u2604\u2606-\u27BF\u2B50\uFE0F\u200D]", "", head)
    h = head + sep + tail
    assert "{{" not in h, slug
    open(os.path.join(ROOT, slug, "index.html"), "w", encoding="utf-8").write(h)
    print("ok", slug)
