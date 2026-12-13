# -*- coding: utf-8 -*-
"""Пишет шаблоны _src/real-0N-*.html в продающем стиле (клиенты Zivert), потом: python _src/build.py"""
import os, json, html
SRC = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(SRC, "sell.css"), encoding="utf-8").read()
I = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "check": '<path d="M4 12l5 5L20 6"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "wa": '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c.3 2 2 3.8 4 4.4l1.2-1.2 2 .8c-.2 1.3-1.4 2-2.6 1.8-3-.5-5.6-3-6.1-6.1C7.3 8 8 6.9 9.3 6.7l.8 2z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "cup": '<path d="M4 9h13v5a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17M8 3v3M12 3v3"/>',
 "smile": '<circle cx="12" cy="12" r="9"/><path d="M8 14a5 5 0 0 0 8 0M9 9.5h.01M15 9.5h.01"/>',
}
def ic(k): return f'<svg viewBox="0 0 24 24">{I[k]}</svg>'

def page(d):
    words = " ".join(f'<span class="w" style="animation-delay:{.1+i*.07:.2f}s">{w}</span>' for i, w in enumerate(d["h1"].split(" ")))
    words = words.replace("[", '<span class="ac">').replace("]", "</span>")
    if d["mode"] == "dk":
        hero = f'''<section class="hero dk" style="padding-bottom:60px"><img src="img/{d["himg"]}" alt="{d["halt"]}" fetchpriority="high">
 <div class="wrap"><div class="lab">{d["label"]}</div><h1>{words}</h1><p class="sub">{d["sub"]}</p>
 <div class="hbt"><a class="btn" href="#calc">{ic("cal")}{d["b1"]}</a><a class="btn2" href="https://wa.me/{d["wa"]}" target="_blank">{ic("wa")}{d["b2"]}</a></div><p class="note">{d["note"]}</p></div></section>
<div class="wrap infow"><div class="info">{"".join(f'<div>{ic(a)}<p style="margin:0"><b>{b}</b><span>{c}</span></p></div>' for a,b,c in d["info"])}</div>
<div class="stats">{"".join(f'<div class="rv"><b>{a}</b><span>{b}</span></div>' for a,b in d["stats"])}</div></div>'''
    else:
        hero = f'''<section class="hero lt"><div class="wrap hgrid"><div style="padding-bottom:90px"><div class="lab">{d["label"]}</div><h1>{words}</h1><p class="sub">{d["sub"]}</p>
 <ul class="pros">{"".join(f'<li><i>{ic(a)}</i>{b}</li>' for a,b in d["pros"])}</ul>
 <div class="hbt"><a class="btn" href="#calc">{ic("cal")}{d["b1"]}</a><a class="btn2" href="https://wa.me/{d["wa"]}" target="_blank">{ic("wa")}{d["b2"]}</a></div></div>
 <div class="hpic"><img src="img/{d["himg"]}" alt="{d["halt"]}" fetchpriority="high"><div class="rate"><b>{d["rating"]}</b><span class="st">★★★★★</span><br>{d["rnote"]}</div></div></div></section>
<div class="wrap"><div class="info">{"".join(f'<div>{ic(a)}<p style="margin:0"><b>{b}</b><span>{c}</span></p></div>' for a,b,c in d["info"])}</div></div>'''
    srv = "".join(f'''<a class="sc rv" href="#calc" style="text-decoration:none"><img src="img/{im}" alt="" loading="lazy"><div class="t"><h3>{t}</h3><p>{p}</p><div class="ft"><span class="pr">{pr}</span><span class="rd">{ic("arrow")}</span></div></div></a>''' for im,t,p,pr in d["srv"])
    steps = "".join(f'<div><i>{i+1:02d}</i>{s}</div>' for i, s in enumerate(d["steps"]))
    revs = "".join(f'''<figure class="rv"><div class="st">★★★★★</div><blockquote>«{html.escape(t)}»</blockquote><div class="who"><i>{n[0]}</i><span>{n}<small>Google Карты</small></span></div></figure>''' for n,t in d["revs"])
    cdata = json.dumps(dict(name=d["name"], wa=d["wa"], ask=d["ask"], fallback=d["fallback"], items=d["items"], **({"times": d["times"]} if d.get("times") else {})), ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{d["title"]}</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{{{{COMMON_CSS}}}}
:root{{{d["vars"]}}}
{CSS}
</style></head><body>
{{{{DEMO}}}}
<header class="bar"><div class="in"><a class="logo" href="#"><b>{d["logo"]}</b><small>{d["logosub"]}</small></a><nav class="nl"><a href="#srv">Услуги</a><a href="#calc">Цены</a><a href="#rev">Отзывы</a><a href="#cnt">Контакты</a></nav><a class="btn" href="#calc">{ic("cal")}{d["barbtn"]}</a></div></header>
{hero}
<section id="srv"><div class="wrap"><div class="sh"><div><div class="lab">{d["slab"]}</div><h2 class="rv">{d["sh"].replace("[",'<span class="ac">').replace("]","</span>")}</h2></div><p class="rv">{d["sp"]}</p></div>
 <div class="srv">{srv}</div><div class="steps rv">{steps}</div></div></section>
<section id="calc" class="alt"><div class="wrap"><div class="sh"><div><div class="lab">Цены</div><h2>{d["ch"]}</h2></div><p>{d["cp"]}</p></div>
 <div class="ord"><div id="cOpts"></div><div class="sum"><div class="k">{d["ck"]}</div><div id="cTot">0 ₸</div><ul id="cList"></ul><input id="cName" placeholder="{d["ph"]}"><select id="cDay"></select>{'<div id="cTimes"></div>' if d.get("times") else ''}<button class="btn" id="cSend" type="button">{ic("wa")}{d["send"]}</button></div></div></div></section>
<section id="rev"><div class="wrap"><div class="sh"><div><div class="lab">Отзывы</div><h2 class="rv">{d["rh"]}</h2></div><p class="rv">{d["rp"]}</p></div><div class="revs">{revs}</div></div></section>
<section id="cnt" style="padding-top:0"><div class="wrap"><div class="cta rv"><div class="t"><h2>{d["cth"]}</h2>
 <p>{ic("pin").replace("<svg","<svg class='ic'")} {d["addr"]}</p><p>{ic("clock").replace("<svg","<svg class='ic'")} {d["hours"]}</p><p>{ic("phone").replace("<svg","<svg class='ic'")} <a href="tel:{d["tel"]}">{d["phone"]}</a></p>
 <div class="hbt"><a class="btn" href="#calc">{ic("cal")}{d["b1"]}</a><a class="btn2" style="background:rgba(255,255,255,.1);color:#fff;border-color:rgba(255,255,255,.2)" href="https://wa.me/{d["wa"]}" target="_blank">{ic("wa")}WhatsApp</a></div></div>
 <iframe loading="lazy" title="Карта" src="https://maps.google.com/maps?q={d["geo"]}&z=16&output=embed"></iframe></div></div></section>
<footer><div class="wrap"><span>© 2026 {d["name"]}</span><span>Актобе</span></div></footer>
<div class="mbar"><a class="btn" href="#calc">{d["b1"]}</a></div>
{{{{FAB}}}}
<script type="application/json" id="cData">{cdata}</script>
{{{{CALC_JS}}}}
{{{{QR}}}}
</body></html>'''

DARK = "--line:rgba(255,255,255,.09);--b2bg:rgba(255,255,255,.06);--b2tx:#fff;--barbg:rgba(16,16,18,.82);--bartx:#fff;--barmut:rgba(255,255,255,.5)"
LIGHT = "--line:rgba(15,30,50,.09);--b2bg:#fff;--barbg:rgba(255,255,255,.86);--barmut:#8A94A3"

SITES = [
 dict(slug="real-01-kofeynya", name="Кофейня", title="Кофе-бар «Кофейня» · Абилкайыр хана, 78 · Актобе", mode="dk",
  vars=f"--bg:#110C09;--card:#1B1410;--card2:#251C16;--alt:#0C0806;--tx:#F3EADF;--hd:#FBF3E8;--mut:#A3958A;--mut2:#CDBFB1;--acc:#E39B4A;--onacc:#1B1006;--accsoft:rgba(227,155,74,.14);--ctabg:#24170E;--sel:#E39B4A;--self:#1B1006;{DARK}",
  logo="КОФЕ<i>ЙНЯ</i>", logosub="КОФЕ-БАР · АКТОБЕ", barbtn="Заказать",
  himg="g1.jpg", halt="Кофе в «Кофейне»", label="Кофе-бар в Актобе",
  h1="Кофе, десерты и завтраки [до полуночи]", sub="Абилкайыр хана, 78. Вечером свободных столов мало — отправьте заказ в WhatsApp и заберите готовым.",
  b1="Заказать навынос", b2="Написать в WhatsApp", note="Открыты каждый день с 9:00 до 00:00",
  info=[("clock","9:00 – 00:00","каждый день"),("pin","Абилкайыр хана, 78","центр Актобе"),("cup","Навынос","без очереди у стойки")],
  stats=[("1057","отзывов на Google Картах"),("4.6","средняя оценка гостей"),("15 часов","работаем каждый день")],
  slab="Меню", sh="Что у нас [берут чаще всего]", sp="Кофе и десерты, которые гости хвалят в отзывах.",
  srv=[("g2.jpg","Кофе","Капучино, раф, латте, американо. Классика и авторские напитки.","от 900 ₸"),("p2.jpg","Десерты","Чизкейки и торты — их хвалят больше всего.","от 1 900 ₸"),("g3.jpg","Завтраки","С 9 утра: выпечка, круассаны, завтрак дня.","от 1 100 ₸")],
  steps=["Выберите позиции","Отправьте в WhatsApp","Бариста готовит","Заберите готовым"],
  ch="Соберите заказ", cp="Отметьте позиции — сумма посчитается сама.", ck="Ваш заказ", ph="Ваше имя", send="Отправить бариста",
  ask="Хочу заказать", fallback="Хочу сделать заказ.", items=[["Американо",900],["Капучино",1300],["Раф",1600],["Латте",1400],["Чай в чайнике",1500],["Чизкейк",1900],["Круассан",1100],["Завтрак",2900]],
  rh="1057 отзывов на картах", rp="Несколько из них.",
  revs=[("Азизбек Аманбаев","Лучшая кофейня в городе. Без вариантов."),("Mig Mca","Очень уютное место, одно из моих любимых. Вкусная еда и отличные десерты. Прихожу часто."),("Joseph Quinlan","Отличная еда, внимательный персонал. Зайдите, если вы в Актобе, — в любое время дня.")],
  cth="Заходите или закажите заранее", addr="пр. Абилкайыр хана, 78, Актобе", hours="каждый день 9:00–00:00", phone="+7 7132 41-44-30", tel="+77132414430", wa="77132414430", geo="50.2874534,57.1731445"),

 dict(slug="real-02-chocolate-royal", name="Chocolate Royal", title="Chocolate Royal · салон красоты · Актобе", mode="lt",
  vars=f"--bg:#FBF7F3;--card:#FFFFFF;--card2:#F4EDE6;--alt:#F4ECE4;--herobg:linear-gradient(180deg,#F1E6DB,#FBF7F3);--tx:#3A2A22;--hd:#2B1D16;--mut:#857469;--mut2:#6B5B51;--acc:#8A5A3B;--onacc:#fff;--accsoft:rgba(138,90,59,.1);--ctabg:#3A2418;--b2tx:#2B1D16;--bartx:#2B1D16;--sel:#8A5A3B;--self:#fff;{LIGHT}",
  logo="Chocolate <i>Royal</i>", logosub="САЛОН КРАСОТЫ · АКТОБЕ", barbtn="Записаться",
  himg="hands.jpg", halt="Маникюр в Chocolate Royal", label="Салон красоты в Актобе",
  h1="Брови, волосы, кожа и [ногти]", sub="Салон на Абилкайыр хана. Каждый день с 10 до 20. Все цены на сайте — выберите услугу и время.",
  pros=[("check","Администратор встретит и предложит кофе"),("star","Мастера, к которым ходят годами"),("cal","Запись на точное время в WhatsApp")],
  b1="Записаться", b2="Задать вопрос", rating="4.6", rnote="111 отзывов на картах",
  info=[("clock","10:00 – 20:00","без выходных"),("pin","Абилкайыр хана","Актобе"),("phone","+7 771 792 60 60","запись и вопросы")],
  slab="Услуги", sh="Четыре направления [в одном салоне]", sp="Мастера: Хадижа — брови, Альмира — косметолог, Николай — окрашивание.",
  srv=[("g1.jpg","Ногти","Маникюр и педикюр с покрытием.","от 8 000 ₸"),("hero.jpg","Волосы","Стрижки и окрашивание у стилистов.","от 8 000 ₸"),("g3.jpg","Брови и кожа","Коррекция, ламинирование, чистка лица.","от 6 000 ₸")],
  steps=["Выберите услугу","Выберите время","Отправьте в WhatsApp","Администратор подтвердит"],
  ch="Цены без сюрпризов", cp="Отметьте услуги — сумма посчитается сразу.", ck="Итого", ph="Ваше имя", send="Записаться в WhatsApp",
  ask="Хочу записаться на", fallback="Хочу записаться.", times=["10:00","12:00","14:00","16:00","18:00"],
  items=[["Коррекция и окрашивание бровей",6000],["Ламинирование бровей",8000],["Женская стрижка",8000],["Окрашивание в 1 тон",25000],["Чистка лица",15000],["Маникюр с покрытием",8000],["Педикюр",10000]],
  rh="Что пишут клиентки", rp="111 отзывов на Google Картах.",
  revs=[("Ssinz St","Хожу к бровисту Хадиже не первый раз. Делает брови идеально. Администратор встречает с улыбкой, и отдельный плюс за вкусный кофе."),("Svetlana Konysbekova","Всегда встретят, помогут снять одежду, угостят кофе или соком. Вкусно пахнет, музыка отличная."),("Алина Исмаилова","Рекомендую мастера Альмиру. Отличный косметолог — вылечила мою пигментацию.")],
  cth="Адрес и часы", addr="пр. Абилкайыр хана, Актобе", hours="каждый день 10:00–20:00", phone="+7 771 792 60 60", tel="+77717926060", wa="77717926060", geo="50.2807117,57.1953553"),

 dict(slug="real-03-dinastiya", name="Династия мастеров", title="Династия мастеров · маникюр и брови · Актобе", mode="lt",
  vars=f"--bg:#FFF8F7;--card:#FFFFFF;--card2:#FBEDEB;--alt:#FCEFEC;--herobg:linear-gradient(180deg,#FBE3DF,#FFF8F7);--tx:#33221F;--hd:#2A1A17;--mut:#8D7570;--mut2:#6E5853;--acc:#D2453A;--onacc:#fff;--accsoft:rgba(210,69,58,.09);--ctabg:#3B1F1B;--b2tx:#2A1A17;--bartx:#2A1A17;--sel:#D2453A;--self:#fff;{LIGHT}",
  logo="Династия <i>мастеров</i>", logosub="BEAUTY STUDIO · АКТОБЕ", barbtn="Записаться",
  himg="p2.jpg", halt="Маникюр в студии «Династия мастеров»", label="Beauty studio на Маметовой, 21",
  h1="Маникюр и брови [без ожидания]", sub="Запишитесь на точное время — и не ждите в холле. Администратор подтвердит запись в WhatsApp.",
  pros=[("check","Маникюр, педикюр, брови, ресницы"),("clock","Приходите ко времени — мастер свободен"),("pin","Маметовой, 21 — подскажем про парковку")],
  b1="Выбрать время", b2="Задать вопрос", rating="4.5", rnote="108 отзывов на картах",
  info=[("cal","Онлайн-запись","на точное время"),("pin","Маметовой, 21","Актобе"),("phone","+7 702 827 24 18","WhatsApp и звонки")],
  slab="Услуги", sh="Что делаем [лучше всего]", sp="По отзывам гости чаще всего приходят на маникюр и брови.",
  srv=[("hero.jpg","Маникюр","Классический и аппаратный, покрытие, дизайн.","от 7 000 ₸"),("p1.jpg","Педикюр","Аппаратный педикюр с покрытием.","от 9 000 ₸"),("g2.jpg","Брови и ресницы","Коррекция, ламинирование, наращивание.","от 3 000 ₸")],
  steps=["Выберите услугу","Выберите время","Отправьте запись","Приходите ко времени"],
  ch="Запись онлайн", cp="Услуга, день, время — администратор подтвердит в WhatsApp.", ck="Стоимость", ph="Ваше имя", send="Отправить запись",
  ask="Хочу записаться на", fallback="Хочу записаться.", times=["10:00","11:30","13:00","14:30","16:00","17:30","19:00"],
  items=[["Маникюр с покрытием",7000],["Педикюр",9000],["Коррекция бровей",3000],["Окрашивание бровей",3000],["Ламинирование бровей",6000],["Наращивание ресниц",9000]],
  rh="108 отзывов на картах", rp="Пишут гости студии.",
  revs=[("Ботагоз Рахимжанова","Очень хороший салон. Делала маникюр и коррекцию бровей, довольна работой мастеров. Спасибо хозяйке за комфортное место."),("Жанна","Милая девушка на ресепшене даже поделилась стульчиком — было много ожидающих. Результат работы Боты радует."),("Aigul Karibayeva","Хороший сервис. Делала коррекцию и покраску бровей. Довольна работой.")],
  cth="Ждём в студии", addr="ул. Маметовой, 21, Актобе", hours="ежедневно по записи", phone="+7 702 827 24 18", tel="+77028272418", wa="77028272418", geo="50.2885951,57.1959547"),

 dict(slug="real-04-hodovka", name="Ходовка", title="Ходовка · ремонт ходовой · Актобе", mode="dk",
  vars=f"--bg:#0B0C0E;--card:#15171A;--card2:#1D2024;--alt:#08090A;--tx:#EEF0F2;--hd:#FFFFFF;--mut:#8D939A;--mut2:#C3C8CE;--acc:#E5322D;--onacc:#fff;--accsoft:rgba(229,50,45,.13);--ctabg:#16181B;--sel:#E5322D;--self:#fff;{DARK}",
  logo="ХОДОВ<i>КА</i>", logosub="СТО · АКТОБЕ", barbtn="Записаться",
  himg="g1.jpg", halt="Мастер под капотом автомобиля", label="СТО на Ломоносова, 17а",
  h1="Ремонт ходовой. Осмотр [бесплатно]", sub="Ходовая, мотор и электрика в одном месте. Скажем, что менять сейчас, а что подождёт, и назовём цену до начала работ.",
  b1="Записаться на осмотр", b2="Получить консультацию", note="Пн–Сб 9:00–18:00 · Ломоносова, 17а",
  info=[("shield","Осмотр 0 ₸","проверим ходовую бесплатно"),("clock","9:00 – 18:00","свободный мастер почти всегда"),("pin","Ломоносова, 17а","Актобе")],
  stats=[("0 ₸","осмотр ходовой"),("90","отзывов на Google Картах"),("3 в 1","ходовая, мотор, электрика")],
  slab="Услуги", sh="Комплексный ремонт [вашей машины]", sp="От стука в подвеске до проводки — берём весь ремонт на себя.",
  srv=[("hero.jpg","Ходовая","Шаровые, рычаги, амортизаторы, сайлентблоки, рулевые тяги.","от 6 000 ₸"),("g3.jpg","Двигатель","Диагностика, обслуживание и ремонт мотора, замена масла.","от 4 000 ₸"),("g1.jpg","Электрика","Проводка, датчики, стартер, генератор, компьютерная диагностика.","от 5 000 ₸")],
  steps=["Бесплатный осмотр","Смета и срок","Ремонт","Выдача с проверкой"],
  ch="Сколько стоит", cp="Отметьте работы — увидите примерную сумму. Точную назовём после осмотра.", ck="Примерно", ph="Имя и марка машины", send="Записаться в WhatsApp",
  ask="Нужно", fallback="Хочу записаться на осмотр.",
  items=[["Осмотр ходовой",0],["Замена шаровой",6000],["Замена рычага",8000],["Амортизаторы (пара)",15000],["Сайлентблоки",12000],["Компьютерная диагностика",5000],["Ремонт электрики",8000],["Замена масла",4000]],
  rh="Отзывы клиентов", rp="90 отзывов на Google Картах.",
  revs=[("Олеся Успанова","Хорошее СТО. Отличный специалист по ходовке, мотору и электричеству в одном лице."),("Askar Ametov","Персонал очень грамотный, слесаря добросовестные. Приеду ещё раз."),("Алемжан Назаров","Всегда есть свободные мастера, качественный осмотр авто.")],
  cth="Приезжайте на осмотр", addr="ул. Ломоносова, 17а, Актобе", hours="Пн–Сб 9:00–18:00", phone="+7 702 915 85 94", tel="+77029158594", wa="77029158594", geo="50.2853249,57.2115571"),

 dict(slug="real-05-zhansen", name="Жансен", title="Стоматология «Жансен» · Актобе", mode="lt",
  vars=f"--bg:#F7FAFD;--card:#FFFFFF;--card2:#EEF4FB;--alt:#EEF4FA;--herobg:linear-gradient(180deg,#DDEBF8,#F7FAFD);--tx:#16253A;--hd:#0F1E33;--mut:#7A8799;--mut2:#56657A;--acc:#1E6FE0;--onacc:#fff;--accsoft:rgba(30,111,224,.08);--ctabg:#0F2A4F;--b2tx:#0F1E33;--bartx:#0F1E33;--sel:#1E6FE0;--self:#fff;{LIGHT}",
  logo="Жан<i>сен</i>", logosub="СТОМАТОЛОГИЯ · АКТОБЕ", barbtn="Записаться",
  himg="p1.jpg", halt="Врач стоматологии «Жансен» с пациентом", label="Стоматология на Бр. Жубановых, 272",
  h1="Лечим зубы [без боли]", sub="Ауыртпай емдейміз. Перелечиваем после других клиник. Цену называем до начала лечения.",
  pros=[("smile","Консультация бесплатно"),("shield","Аккуратно перелечиваем чужие пломбы и каналы"),("check","Объясняем на казахском и русском")],
  b1="Записаться", b2="Задать вопрос", rating="5.0", rnote="все отзывы — пять звёзд",
  info=[("clock","Пн–Сб 9:00–19:00","воскресенье — выходной"),("pin","Бр. Жубановых, 272","рядом БСМП, автобусы 11, 20, 24, 48"),("phone","+7 776 797 18 18","запись и вопросы")],
  slab="Лечение", sh="Чем [поможем]", sp="Врачи: Алмат Ордабаевич Жеткергенов, Сержан, Ержан — их по именам благодарят в отзывах.",
  srv=[("g2.jpg","Лечение без боли","Кариес, пульпит, лечение каналов под анестезией.","от 13 000 ₸"),("hero.jpg","Перелечивание","Исправим пломбу или канал после другой клиники.","после осмотра"),("p2.jpg","Коронки и удаление","Протезирование, удаление, профгигиена.","от 8 000 ₸")],
  steps=["Бесплатная консультация","План и цена","Лечение без боли","Гарантия"],
  ch="Цены", cp="Консультация бесплатно. Точную стоимость лечения врач скажет после осмотра.", ck="Примерно", ph="Ваше имя", send="Записаться в WhatsApp",
  ask="Интересует", fallback="Хочу записаться на консультацию.", times=["9:00","11:00","13:00","15:00","17:00"],
  items=[["Консультация",0],["Профгигиена",15000],["Пломба",13000],["Лечение каналов",30000],["Удаление зуба",8000],["Коронка",60000]],
  rh="Пишут пациенты", rp="Отзывы с Google Карт, один — на казахском.",
  revs=[("Мира Рамазанкызы","Басқа стоматологияда дұрыс емделмеген тісімді осында кәсіби түрде қайта емдеп берді. Ауыртпай, түсіндіріп, өте ұқыпты жасады."),("Бауыржан Абил","Огромная благодарность врачу Алмату Ордабаевичу — безболезненно и качественно."),("Данагул Козданова","Ребята-стоматологи очень вежливые. Спасибо Сержану, Ержану и Еркошу!")],
  cth="Как добраться", addr="ул. Братьев Жубановых, 272 — у угла с Макаренко", hours="Пн–Сб 9:00–19:00", phone="+7 776 797 18 18", tel="+77767971818", wa="77767971818", geo="50.2963182,57.1463502"),
]

for d in SITES:
    open(os.path.join(SRC, d["slug"] + ".html"), "w", encoding="utf-8").write(page(d))
    print("tpl", d["slug"])
