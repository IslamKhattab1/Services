# -*- coding: utf-8 -*-
"""Static site generator for the Services storefront.

Usage:  python3 build.py
Writes index.html, service-<slug>.html, en/index.html, en/service-<slug>.html,
404.html. Content lives in content.py.
"""
import os
import html
from urllib.parse import quote

from content import (SITE, STATS, RATING, PACKAGES, ADDONS, DELIVERABLES, STEPS,
                     NEEDS, PAYMENT, FAQ, SERVICES, REVIEWS)
import reviews as RV

ROOT = os.path.dirname(os.path.abspath(__file__))
CB = SITE["canonical_base"]


def e(s):
    return html.escape(s, quote=True)


def wa(msg):
    return "https://wa.me/" + SITE["wa"] + "?text=" + quote(msg, safe="")


def mailto(subject, body):
    return ("mailto:" + SITE["email"] + "?subject=" + quote(subject, safe="")
            + "&body=" + quote(body, safe=""))


L = {
    "ar": {"dir": "rtl", "base": "", "asset": "", "html_lang": "ar", "other": "en", "other_label": "EN"},
    "en": {"dir": "ltr", "base": "", "asset": "../", "html_lang": "en", "other": "ar", "other_label": "ع"},
}


def url(lang, path):
    return L[lang]["base"] + path


def head(lang, title, desc, canonical, ar_url, en_url):
    d = L[lang]
    b = d["asset"]
    return f"""<!DOCTYPE html>
<html lang="{d['html_lang']}" dir="{d['dir']}" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t;}}catch(err){{}}</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#2B2D42">
<link rel="canonical" href="{e(canonical)}">
<link rel="alternate" hreflang="ar" href="{e(ar_url)}">
<link rel="alternate" hreflang="en" href="{e(en_url)}">
<link rel="alternate" hreflang="x-default" href="{e(ar_url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Islam Khattab">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:locale" content="{'ar_EG' if lang == 'ar' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'ar' else 'ar_EG'}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<link rel="icon" type="image/svg+xml" href="{b}assets/favicon.svg">
<link rel="apple-touch-icon" href="{b}assets/favicon.svg">
<link rel="preload" href="{b}assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{b}assets/fonts/plex-arabic-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{b}assets/fonts/plex-arabic-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}styles.css">
</head>"""


ICON_WA = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.9 9.9 0 004.79 1.22h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0012.04 2zm0 18.15h-.01a8.2 8.2 0 01-4.18-1.15l-.3-.18-3.11.82.83-3.04-.2-.31a8.19 8.19 0 01-1.26-4.38c0-4.54 3.7-8.24 8.24-8.24 2.2 0 4.27.86 5.82 2.42a8.18 8.18 0 012.41 5.83c0 4.54-3.7 8.23-8.24 8.23zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.79.98-.14.16-.29.19-.54.06-.25-.12-1.05-.39-2-1.23-.74-.66-1.24-1.47-1.38-1.72-.14-.25-.02-.39.11-.51.11-.11.25-.29.37-.43.13-.14.17-.25.25-.41.08-.16.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48c-.16 0-.43.06-.66.31-.23.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.16 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.07.14-1.18-.06-.11-.22-.17-.47-.29z"/></svg>')
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="M3.2 6.2l8.8 6.3 8.8-6.3"/></svg>'
ICON_MOON = '<svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A8.5 8.5 0 1111.2 3a6.6 6.6 0 009.8 9.8z"/></svg>'
ICON_SUN = '<svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.4 5.4l1.6 1.6M17 17l1.6 1.6M18.6 5.4L17 7M7 17l-1.6 1.6"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'


def header(lang, other_href, active=""):
    d = L[lang]
    b = d["base"]
    ar = lang == "ar"
    nav = [
        ("index.html", "الخدمات" if ar else "Services", "services"),
        ("index.html#how", "كيف نعمل" if ar else "How it works", "how"),
        ("index.html#faq", "الأسئلة" if ar else "FAQ", "faq"),
        ("index.html#contact", "تواصل" if ar else "Contact", "contact"),
    ]
    items = "".join(
        '<a href="{u}"{c}>{t}</a>'.format(
            u=url(lang, u),
            t=e(t),
            c=' class="is-active"' if k == active else "",
        )
        for u, t, k in nav
    )
    return f"""<a class="skip" href="#main">{'تخطَّ إلى المحتوى' if ar else 'Skip to content'}</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="{b}index.html" aria-label="{e(SITE['name_ar'] if ar else SITE['name_en'])}">
      <span class="logo">{'إسلام' if ar else 'Islam'}<span class="logo-accent">{' خطاب' if ar else ' Khattab'}</span></span>
      <span class="brand-txt"><small>{e(SITE['tagline_ar'] if ar else SITE['tagline_en'])}</small></span>
    </a>
    <nav class="nav" id="site-nav" aria-label="{'صفحات الموقع' if ar else 'Site pages'}">{items}</nav>
    <div class="tools">
      <a class="icon-btn lang-btn" href="{other_href}" hreflang="{d['other']}" aria-label="{'Switch to English' if ar else 'التبديل إلى العربية'}">{d['other_label']}</a>
      <button class="icon-btn" type="button" data-theme-toggle aria-label="{'تبديل الوضع الليلي' if ar else 'Toggle dark mode'}">{ICON_MOON}{ICON_SUN}</button>
      <button class="icon-btn menu-btn" type="button" data-menu aria-expanded="false" aria-controls="site-nav" aria-label="{'القائمة' if ar else 'Menu'}">{ICON_MENU}</button>
    </div>
  </div>
</header>"""


def footer(lang):
    ar = lang == "ar"
    b = L[lang]["base"]
    a = L[lang]["asset"]
    order_msg = ("مرحبًا إسلام، شاهدت صفحة الخدمات وأريد مناقشة مشروع."
                 if ar else "Hello Islam, I saw your services page and would like to discuss a project.")
    return f"""<footer class="site-foot" id="contact">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <a class="brand" href="{b}index.html">
        <span class="logo">{'إسلام' if ar else 'Islam'}<span class="logo-accent">{' خطاب' if ar else ' Khattab'}</span></span>
        <span class="brand-txt"><small>{e(SITE['tagline_ar'] if ar else SITE['tagline_en'])}</small></span>
      </a>
      <p class="muted">{'أعمل مع فرق في الخليج ومصر عن بُعد. أرد على أول رسالة عادةً خلال ساعة.' if ar else 'I work remotely with teams across the Gulf and Egypt, and answer a first message usually within the hour.'}</p>
      <div class="foot-actions">
        <a class="btn btn-primary btn-sm" href="{e(wa(order_msg))}" target="_blank" rel="noopener">{ICON_WA}<span>{'واتساب' if ar else 'WhatsApp'}</span></a>
        <a class="btn btn-ghost btn-sm" href="{e(mailto('استفسار عن الخدمات' if ar else 'Services enquiry', order_msg))}">{ICON_MAIL}<span>{e(SITE['email'])}</span></a>
      </div>
    </div>
    <nav class="foot-nav" aria-label="{'روابط' if ar else 'Links'}">
      <a href="{b}index.html">{'الخدمات' if ar else 'Services'}</a>
      <a href="{b}index.html#how">{'كيف نعمل' if ar else 'How it works'}</a>
      <a href="{b}index.html#faq">{'الأسئلة الشائعة' if ar else 'FAQ'}</a>
      <a href="{e(SITE['portfolio'])}" target="_blank" rel="noopener">{'معرض الأعمال' if ar else 'Portfolio'}</a>
      <a href="{e(SITE['linkedin'])}" target="_blank" rel="noopener">LinkedIn</a>
    </nav>
  </div>
  <div class="wrap foot-base">
    <p class="muted">© <span id="year">2026</span> {e(SITE['name_ar'] if ar else SITE['name_en'])}</p>
    <p class="muted">{'الأسعار بالدولار الأمريكي، وتُحتسب بالجنيه المصري عند الطلب.' if ar else 'Prices are in US dollars; Egyptian pound pricing on request.'}</p>
  </div>
</footer>
<script src="{a}app.js" defer></script>"""


def rating_badge(lang, small=False):
    ar = lang == "ar"
    cls = "badge" + (" badge-sm" if small else "")
    return (f'<span class="{cls}"><span class="star" aria-hidden="true">★</span>'
            f'<b>{RATING["score"]}</b><span class="badge-sep">·</span>'
            f'<span>{RATING["count"]} {"تقييمًا" if ar else "reviews"}</span></span>')


def stats_strip(lang):
    ar = lang == "ar"
    cells = "".join(
        f'<div class="stat"><b>{s["n"]}</b><span>{e(s["ar"] if ar else s["en"])}</span></div>'
        for s in STATS
    )
    return f'<div class="stats">{cells}</div>'


def deliverables(lang):
    ar = lang == "ar"
    rows = "".join(
        f'<li><b>{e(d["t_ar"] if ar else d["t_en"])}</b><span>{e(d["d_ar"] if ar else d["d_en"])}</span></li>'
        for d in DELIVERABLES
    )
    return f"""<section class="section" id="deliverables">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">{'ماذا تستلم' if ar else 'What you get'}</span>
      <h2>{'خمسة أشياء تصل مع كل باقة' if ar else 'Five things that come with every package'}</h2>
    </div>
    <ul class="getlist">{rows}</ul>
  </div>
</section>"""


def steps_block(lang, with_needs=True):
    ar = lang == "ar"
    ol = "".join(
        f'<li><span class="step-n">{i + 1}</span><p>{e(s["ar"] if ar else s["en"])}</p></li>'
        for i, s in enumerate(STEPS)
    )
    needs = ""
    if with_needs:
        items = "".join(f'<li>{e(n["ar"] if ar else n["en"])}</li>' for n in NEEDS)
        needs = f"""<div class="needs">
      <h3>{'ما أحتاجه منك في أول رسالة' if ar else 'What I need from you in the first message'}</h3>
      <ul>{items}</ul>
    </div>"""
    return f"""<section class="section" id="how">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">{'كيف نعمل' if ar else 'How we work'}</span>
      <h2>{'خمس خطوات من أول رسالة إلى التسليم' if ar else 'Five steps from your first message to delivery'}</h2>
    </div>
    <ol class="steps">{ol}</ol>
    {needs}
  </div>
</section>"""


def payment_block(lang):
    ar = lang == "ar"
    rows = "".join(
        f'<div class="pay-row"><b>{e(r["ar_l"] if ar else r["en_l"])}</b><span>{e(r["ar_d"] if ar else r["en_d"])}</span></div>'
        for r in PAYMENT["rows"]
    )
    return f"""<section class="section" id="payment">
  <div class="wrap">
    <div class="pay-band">
      <div class="pay-head">
        <span class="eyebrow">{'الدفع والشروط' if ar else 'Payment and terms'}</span>
        <h2>{e(PAYMENT['head_ar'] if ar else PAYMENT['head_en'])}</h2>
      </div>
      <div class="pay-rows">{rows}</div>
      <p class="pay-note">{e(PAYMENT['note_ar'] if ar else PAYMENT['note_en'])}</p>
    </div>
  </div>
</section>"""


def faq_block(lang):
    ar = lang == "ar"
    items = "".join(
        f"""<details class="faq-item"><summary>{e(f['q_ar'] if ar else f['q_en'])}</summary>
      <div class="faq-a"><p>{e(f['a_ar'] if ar else f['a_en'])}</p></div></details>"""
        for f in FAQ
    )
    return f"""<section class="section" id="faq">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">{'الأسئلة' if ar else 'FAQ'}</span>
      <h2>{'أسئلة تُسأل قبل البدء' if ar else 'Questions asked before we start'}</h2>
    </div>
    <div class="faq">{items}</div>
  </div>
</section>"""


def svc_badge(lang, svc):
    ar = lang == "ar"
    if not svc.get("reviews"):
        label = "جديد" if ar else "New"
        return '<span class="badge badge-sm">' + label + '</span>'
    return (f'<span class="badge badge-sm"><span class="star" aria-hidden="true">★</span>'
            f'<b>{svc["rating"]}</b><span class="badge-sep">·</span>'
            f'<span>{svc["reviews"]} {"تقييمًا" if ar else "reviews"}</span></span>')


def tags_block(lang, svc):
    ar = lang == "ar"
    tags = svc["tags_ar"] if ar else svc["tags_en"]
    chips = "".join(f'<span class="tag">{e(t)}</span>' for t in tags)
    return f'<div class="tags">{chips}</div>'


def gallery_block(lang, svc):
    ar = lang == "ar"
    b = L[lang]["asset"]
    imgs = svc["gallery"]
    if not imgs:
        return ""
    main = imgs[0]
    thumbs = "".join(
        f'<button class="thumb{" is-on" if i == 0 else ""}" type="button" data-shot="{b}assets/img/gallery/{g}.webp">'
        f'<img src="{b}assets/img/gallery/{g}.webp" alt="" width="200" height="120"></button>'
        for i, g in enumerate(imgs)
    )
    return f"""<section class="block gallery-block">
        <h2>{'أعمال من نفس النوع' if ar else 'Work of the same kind'}</h2>
        <figure class="gallery">
          <img class="gallery-main" id="gallery-main" src="{b}assets/img/gallery/{main}.webp" alt="{'نموذج من أعمال إسلام خطاب' if ar else 'A sample of Islam Khattab work'}" width="1100" height="660">
          <div class="thumbs">{thumbs}</div>
        </figure>
      </section>"""


def provider_block(lang):
    ar = lang == "ar"
    b = L[lang]["asset"]
    return f"""<section class="section" id="provider">
  <div class="wrap">
    <div class="provider">
      <img class="provider-photo" src="{b}assets/img/islam-khattab.webp" alt="{e(SITE['name_ar'] if ar else SITE['name_en'])}" width="500" height="500">
      <div class="provider-body">
        <h2>{e(SITE['name_ar'] if ar else SITE['name_en'])}</h2>
        <p class="provider-role">{e(SITE['tagline_ar'] if ar else SITE['tagline_en'])}</p>
        <p class="muted">{'أعمل مع فرق في الخليج ومصر عن بُعد: لوحات مؤشرات وتقارير تنفيذية على Excel وPower BI وLooker Studio، من ملف البيانات الخام إلى تقرير يُستخدم كل شهر.' if ar else 'I work remotely with teams across the Gulf and Egypt: dashboards and management reports in Excel, Power BI and Looker Studio, from a raw data file to a report used every month.'}</p>
        <div class="provider-stats">
          <div><b>{RATING['score']}</b><span>{'من 65 تقييمًا' if ar else 'from 65 reviews'}</span></div>
          <div><b>341</b><span>{'مشروعًا منفَّذًا' if ar else 'projects delivered'}</span></div>
          <div><b>{'2–3' if ar else '2–3'}</b><span>{'أيام عمل للتسليم' if ar else 'working days to deliver'}</span></div>
        </div>
      </div>
    </div>
  </div>
</section>"""


def review_cards(lang, items):
    ar = lang == "ar"
    out = ""
    for r in items:
        text = r["text_ar"]
        note = ""
        if not ar:
            if r["text_en"]:
                text = r["text_en"]
            else:
                note = '<span class="rev-note">(written in Arabic)</span>'
        out += f"""<article class="rev">
        <div class="rev-top"><span class="stars" aria-label="{r['rating']}">{'★' * r['stars']}</span><b>{r['rating']}</b></div>
        <p class="rev-text">{e(text)}</p>
        {note}
        <div class="rev-who"><b>{e(r['name_ar'] if ar else r['name_en'])}</b><span>{e(r['work_ar'] if ar else r['work_en'])}</span></div>
      </article>"""
    return out


def dist_block(lang, items, total_label):
    ar = lang == "ar"
    d = RV.distribution(items)
    total = sum(d.values()) or 1
    rows = ""
    for star in (5, 4, 3, 2, 1):
        pct = round(d[star] * 100 / total)
        rows += (f'<div class="dist-row"><span class="dist-star">{star} ★</span>'
                 f'<span class="dist-bar"><i style="width:{pct}%"></i></span>'
                 f'<span class="dist-n">{d[star]}</span></div>')
    return f'<div class="dist"><div class="dist-head"><b>{total_label}</b></div>{rows}</div>'


def reviews_block(lang, key=None, limit=None):
    ar = lang == "ar"
    items = RV.for_key(key) if key else RV.ALL
    if key and not items:
        msg = ('لا توجد تقييمات على هذه الخدمة بعد. '
               'تقييماتي السابقة على الخدمات الأخرى معروضة في الصفحة الرئيسية.'
               if ar else 'No reviews on this service yet. My reviews on the other services are on the home page.')
        return f"""<section class="section" id="reviews">
  <div class="wrap">
    <div class="section-head"><h2>{'تقييمات العملاء' if ar else 'Client reviews'}</h2><p class="muted">{msg}</p></div>
  </div>
</section>"""
    shown = items[:limit] if limit else items
    avg = (f'{RATING["score"]}' if not key else (next((x["rating"] for x in SERVICES if x["key"] == key), RATING["score"])))
    label = f'{avg} · {len(items)} {"تقييمًا" if ar else "reviews"}'
    hidden_block = ""
    if len(shown) > 8:
        hidden_block = (f'<div class="revs revs-more" id="revs-more" hidden>{review_cards(lang, shown[8:])}</div>'
                        f'<button class="btn btn-ghost revs-toggle" type="button" data-revs-toggle>'
                        f'{"عرض كل التقييمات (" + str(len(shown)) + ")" if ar else "Show all " + str(len(shown)) + " reviews"}</button>')
    note_tail = ('كل تقييم معروض بعنوان الخدمة التي كُتب عنها، والنص كما كتبه العميل.'
                 if ar else "Each review is shown with the service it was written for, and the text is the client's own.")
    more = ""
    if limit and len(items) > limit:
        more = f'<p class="muted small">{"عرض" if ar else "Showing"} {limit} {"من" if ar else "of"} {len(items)}</p>'
    return f"""<section class="section" id="reviews">
  <div class="wrap">
    <div class="section-head row">
      <div>
        <span class="eyebrow">{'آراء العملاء' if ar else 'Client reviews'}</span>
        <h2>{'تقييمات العملاء' if ar else 'Client reviews'}</h2>
      </div>
    </div>
    {dist_block(lang, items, label)}
    <div class="revs" id="revs">{review_cards(lang, shown[:8])}</div>
    {hidden_block}
    {more}
    <p class="muted small">{note_tail}</p>
  </div>
</section>"""


def order_message(lang, service, pkg_label, pkg_price, addon_labels, total):
    if lang == "ar":
        adds = "، ".join(addon_labels) if addon_labels else "بدون إضافات"
        return (f"مرحبًا إسلام،\nأريد طلب خدمة: {service}\nالباقة: {pkg_label} — ${pkg_price}\n"
                f"الإضافات: {adds}\nالإجمالي التقديري: ${total}\n"
                "سأرسل ملف البيانات والقرار المطلوب بعد تأكيد النطاق.")
    adds = ", ".join(addon_labels) if addon_labels else "No add-ons"
    return (f"Hello Islam,\nI would like to order: {service}\nPackage: {pkg_label} — ${pkg_price}\n"
            f"Add-ons: {adds}\nEstimated total: ${total}\n"
            "I will send the data file and the decision it should serve once the scope is confirmed.")


def tiers(lang, svc):
    ar = lang == "ar"
    out = ""
    for p in PACKAGES:
        name = p["ar"] if ar else p["en"]
        inc = "".join(f"<li>{e(x)}</li>" for x in (p["inc_ar"] if ar else p["inc_en"]))
        flag = ('<span class="tier-flag">الأنسب لأغلب الفرق</span>' if ar
                else '<span class="tier-flag">Best fit for most teams</span>')
        out += f"""<label class="tier{' is-pop' if p['popular'] else ''}">
        <input type="radio" name="pkg" value="{p['slug']}" data-price="{p['price']}" data-label="{e(name)}"{' checked' if p['popular'] else ''}>
        <div class="tier-top"><span class="tier-name">{e(name)}</span>{flag if p['popular'] else ''}</div>
        <p class="tier-for">{e(p['for_ar'] if ar else p['for_en'])}</p>
        <div class="tier-price"><span class="now">${p['price']}</span><s>${p['was']}</s><span class="sar">≈ {p['sar']} {'ر.س' if ar else 'SAR'}</span></div>
        <div class="tier-meta"><span>{'المدة' if ar else 'Duration'}: {e(p['dur_ar'] if ar else p['dur_en'])}</span><span>{'التعديلات' if ar else 'Revisions'}: {e(p['rev_ar'] if ar else p['rev_en'])}</span></div>
        <ul class="tier-inc">{inc}</ul>
      </label>"""
    fine = ('كل الباقات تشمل ملفًا قابلًا للتعديل، وشرحًا للتحديث، وبياناتك لا تُشارك مع أحد. '
            'الأسعار قبل الخصم معروضة مشطوبة.' if ar else
            'Every package includes an editable file and a walkthrough, and your data is never shared with anyone. '
            'Pre-discount prices are shown struck through.')
    return out, fine


def addons(lang):
    ar = lang == "ar"
    out = ""
    for a in ADDONS:
        out += f"""<label class="addon">
        <input type="checkbox" form="order-form" name="addon" value="{a['slug']}" data-price="{a['price']}" data-label="{e(a['ar'] if ar else a['en'])}">
        <span class="addon-body"><b>{e(a['ar'] if ar else a['en'])}</b><span>{e(a['ar_d'] if ar else a['en_d'])}</span></span>
        <span class="addon-price" dir="ltr">+${a['price']}</span>
      </label>"""
    return out


def order_card(lang, svc):
    ar = lang == "ar"
    default = next(p for p in PACKAGES if p["popular"])
    msg = order_message(lang, svc["t_ar"] if ar else svc["t_en"],
                        default["ar"] if ar else default["en"], default["price"], [], default["price"])
    subject = ("طلب خدمة: " if ar else "Service order: ") + (svc["t_ar"] if ar else svc["t_en"])
    return f"""<div class="order-card" id="order-card" data-service="{e(svc['t_ar'] if ar else svc['t_en'])}">
      <div class="oc-head"><span>{'ملخص الطلب' if ar else 'Order summary'}</span>{rating_badge(lang, small=True)}</div>
      <div class="oc-row"><span>{'الخدمة' if ar else 'Service'}</span><b>{e(svc['t_ar'] if ar else svc['t_en'])}</b></div>
      <div class="oc-row"><span>{'الباقة' if ar else 'Package'}</span><b id="sum-pkg">{e(default['ar'] if ar else default['en'])}</b></div>
      <div class="oc-row"><span>{'الإضافات' if ar else 'Add-ons'}</span><b id="sum-addons">{'بدون إضافات' if ar else 'No add-ons'}</b></div>
      <div class="oc-total"><span>{'الإجمالي التقديري' if ar else 'Estimated total'}</span><b id="sum-total">${default['price']}</b></div>
      <a class="btn btn-primary btn-block" id="wa-link" href="{e(wa(msg))}" target="_blank" rel="noopener" data-subject="{e(subject)}">{ICON_WA}<span>{'اطلب على واتساب' if ar else 'Order on WhatsApp'}</span></a>
      <a class="btn btn-ghost btn-block" id="mail-link" href="{e(mailto(subject, msg))}">{ICON_MAIL}<span>{'أو أرسل بريدًا' if ar else 'Or send an email'}</span></a>
      <p class="oc-note">{'الإجمالي تقديري، والنطاق النهائي يُثبَّت بعد مراجعة بياناتك. الدفع 50% مقدم والباقي عند التسليم، وتفاصيل الدفع تُرسل لك على انفراد بعد تأكيد الطلب.' if ar else 'The total is a guide; the final scope is fixed after I review your data. Payment is 50% upfront with the balance on delivery, and payment details are sent to you privately after the order is confirmed.'}</p>
    </div>"""


def card(lang, svc):
    ar = lang == "ar"
    pmin = min(p["price"] for p in PACKAGES)
    dmin = PACKAGES[0]
    return f"""<a class="svc-card" href="{url(lang, 'service-' + svc['slug'] + '.html')}">
      <div class="card-media"><img src="{L[lang]['asset']}assets/img/{svc['img']}" alt="{'نموذج من أعمال إسلام خطاب' if ar else 'A sample of Islam Khattab work'}: {e(svc['t_ar'] if ar else svc['t_en'])}" width="1200" height="750"></div>
      <div class="card-body">
        <div class="card-top"><span class="card-num">{svc['num']}</span>{svc_badge(lang, svc)}</div>
        <h3>{e(svc['t_ar'] if ar else svc['t_en'])}</h3>
        <p class="card-desc">{e(svc['short_ar'] if ar else svc['short_en'])}</p>
        <ul class="card-meta">
          <li><b>{'من' if ar else 'from'} ${pmin}</b></li>
          <li>{e(dmin['dur_ar'] if ar else dmin['dur_en'])}</li>
        </ul>
        <span class="card-cta">{'تفاصيل الخدمة' if ar else 'View service'} <span aria-hidden="true">{'←' if ar else '→'}</span></span>
      </div>
    </a>"""


def cta_band(lang):
    ar = lang == "ar"
    msg = ("مرحبًا إسلام، أريد بدء مشروع." if ar else "Hello Islam, I would like to start a project.")
    return f"""<section class="section">
  <div class="wrap">
    <div class="cta-band">
      <div>
        <h2>{'جاهز تبدأ؟' if ar else 'Ready to start?'}</h2>
        <p>{'اختر الخدمة والباقة، وأرسل أول رسالة بملفك. أرد عليك عادةً خلال ساعة، وأحدّد النطاق قبل البدء.' if ar else 'Pick the service and the package, then send your file in a first message. I usually reply within the hour and fix the scope before starting.'}</p>
      </div>
      <div class="cta-actions">
        <a class="btn btn-primary" href="{e(wa(msg))}" target="_blank" rel="noopener">{ICON_WA}<span>{'ابدأ على واتساب' if ar else 'Start on WhatsApp'}</span></a>
        <a class="btn btn-ghost" href="{e(mailto('بدء مشروع' if ar else 'Start a project', msg))}">{ICON_MAIL}<span>{'أرسل بريدًا' if ar else 'Send an email'}</span></a>
      </div>
    </div>
  </div>
</section>"""


def index_page(lang):
    ar = lang == "ar"
    other = "en/index.html" if ar else "../index.html"
    title = (SITE["title_ar"] + " — الخدمات") if ar else (SITE["title_en"] + " — Services")
    desc = ("أربع خدمات تحليل بيانات: لوحات Excel التفاعلية، لوحات Power BI، تقارير Looker Studio، "
            "وتدريب إعداد لوحة إكسل. ثلاث باقات بأسعار ومدة وتعديلات واضحة، وطلب مباشر على واتساب."
            if ar else
            "Four data services: interactive Excel dashboards, Power BI dashboards, Looker Studio reporting, "
            "and Excel dashboard training. Three packages with clear prices, durations and revisions, ordered directly on WhatsApp.")
    canonical = CB + ("index.html" if ar else "en/index.html")
    hero_msg = ("مرحبًا إسلام، شاهدت صفحة الخدمات وأريد مناقشة مشروع." if ar else
                "Hello Islam, I saw your services page and would like to discuss a project.")
    cards = "".join(card(lang, s) for s in SERVICES)
    return "\n".join([
        head(lang, title, desc, canonical, CB + "index.html", CB + "en/index.html"),
        header(lang, other, active="services"),
        '<main id="main">',
        f"""<section class="hero">
  <div class="wrap hero-in">
    <span class="eyebrow">{'الخدمات' if ar else 'Services'}</span>
    <h1>{'خدمات تحليل البيانات ولوحات <span class="grad">المؤشرات</span>' if ar else 'Data analysis and dashboard <span class="grad">services</span>'}</h1>
    <p class="lead">{'أربع خدمات تغطي الطريق من ملف البيانات الخام إلى تقرير تستخدمه كل شهر. كل خدمة بباقات ثلاث، بأسعار ومدد وتعديلات واضحة، والطلب يبدأ برسالة واحدة.' if ar else 'Four services covering the path from a raw data file to a report you use every month. Every service comes with three packages, clear prices, durations and revisions, and an order starts with one message.'}</p>
    <div class="hero-badges">{rating_badge(lang)}<span class="badge">{'341 مشروعًا · 156 عميلًا · 12 دولة' if ar else '341 projects · 156 clients · 12 countries'}</span></div>
    <div class="hero-cta">
      <a class="btn btn-primary" href="#services">{'استعرض الخدمات' if ar else 'Browse the services'}</a>
      <a class="btn btn-ghost" href="{e(wa(hero_msg))}" target="_blank" rel="noopener">{ICON_WA}<span>{'اسأل على واتساب' if ar else 'Ask on WhatsApp'}</span></a>
    </div>
    {stats_strip(lang)}
  </div>
</section>""",
        f"""<section class="section" id="services">
  <div class="wrap">
    <div class="section-head">
      <h2>{'أربع خدمات، كل واحدة بباقاتها' if ar else 'Four services, each with its packages'}</h2>
      <p class="muted">{'الأسعار تبدأ من $69 للتقرير السريع، وتصل إلى $259 للنظام المتكامل. أي عمل خارج الباقات يُتفق على نطاقه وتكلفته بعد مراجعة بياناتك.' if ar else 'Prices start at $69 for a quick report and go to $259 for a full reporting build. Any work outside the packages is scoped and priced after I review your data.'}</p>
    </div>
    <div class="cards">{cards}</div>
  </div>
</section>""",
        deliverables(lang),
        steps_block(lang),
        payment_block(lang),
        reviews_block(lang, limit=12),
        provider_block(lang),
        faq_block(lang),
        cta_band(lang),
        "</main>",
        footer(lang),
    ])


def service_page(lang, svc):
    ar = lang == "ar"
    name = svc["t_ar"] if ar else svc["t_en"]
    short = svc["short_ar"] if ar else svc["short_en"]
    other = ("en/service-" + svc["slug"] + ".html") if ar else ("../service-" + svc["slug"] + ".html")
    title = f"{name} — {SITE['name_ar'] if ar else SITE['name_en']}"
    desc = short
    canonical = CB + ("" if ar else "en/") + "service-" + svc["slug"] + ".html"
    t_html, fine = tiers(lang, svc)
    get = "".join(f"<li>{e(x)}</li>" for x in (svc["get_ar"] if ar else svc["get_en"]))
    tech = "".join(f"<li>{e(x)}</li>" for x in (svc["tech_ar"] if ar else svc["tech_en"]))
    b = L[lang]["base"]
    a = L[lang]["asset"]
    return "\n".join([
        head(lang, title, desc, canonical, CB + "service-" + svc["slug"] + ".html",
             CB + "en/service-" + svc["slug"] + ".html"),
        header(lang, other, active="services"),
        '<main id="main">',
        f"""<div class="wrap crumbs">
    <a href="{b}index.html">{'الخدمات' if ar else 'Services'}</a>
    <span aria-hidden="true">/</span>
    <span>{e(name)}</span>
  </div>""",
        f"""<div class="wrap listing">
    <div class="listing-main">
      <header class="listing-head">
        <span class="eyebrow">{'خدمة' if ar else 'Service'} {svc['num']}</span>
        <h1>{e(name)}</h1>
        <p class="lead">{e(short)}</p>
        <div class="listing-badges">{svc_badge(lang, svc)}{tags_block(lang, svc)}</div>
      </header>
      {gallery_block(lang, svc)}

      <section class="block">
        <h2>{'لمن تناسب' if ar else 'A good fit if'}</h2>
        <p>{e(svc['suits_ar'] if ar else svc['suits_en'])}</p>
      </section>
      <section class="block">
        <h2>{'ماذا تستلم' if ar else 'What you receive'}</h2>
        <ul class="ticks">{get}</ul>
      </section>
      <section class="block">
        <h2>{'التفاصيل التقنية' if ar else 'Technical details'}</h2>
        <ul class="ticks">{tech}</ul>
      </section>
      <section class="block" id="packages">
        <h2>{'الباقات والأسعار' if ar else 'Packages and prices'}</h2>
        <p class="muted">{'اختر باقة ليتحدّث ملخص الطلب. الأسعار بالدولار، وقبل الخصم معروضة مشطوبة.' if ar else 'Pick a package and the order summary updates. Prices are in US dollars, with the pre-discount price shown struck through.'}</p>
        <form class="tiers" id="order-form">{t_html}</form>
        <p class="fine">{e(fine)}</p>
      </section>
      <section class="block" id="addons">
        <h2>{'إضافات اختيارية' if ar else 'Optional add-ons'}</h2>
        <p class="muted">{'تُضاف إلى أي باقة بسعر ثابت، وتُحسب مرة واحدة، وتُطلب في أول رسالة.' if ar else 'Added to any package at a fixed price, charged once, and asked for in the first message.'}</p>
        <div class="addons">{addons(lang)}</div>
      </section>
    </div>
    <aside class="listing-aside">
      {order_card(lang, svc)}
    </aside>
  </div>""",
        steps_block(lang),
        faq_block(lang),
        reviews_block(lang, key=svc['key']),
        provider_block(lang),
        cta_band(lang),
        "</main>",
        f"""<div class="mobar" id="mobar">
    <div class="mobar-in">
      <div class="mobar-sum"><span>{'الإجمالي التقديري' if ar else 'Estimated total'}</span><b id="bar-total">${next(p['price'] for p in PACKAGES if p['popular'])}</b></div>
      <button class="btn btn-primary" type="button" data-scroll-order>{'اطلب الآن' if ar else 'Order now'}</button>
    </div>
  </div>""",
        footer(lang),
    ])


def page_404():
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>الصفحة غير موجودة — إسلام خطاب</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<main id="main" class="wrap notfound">
  <span class="mark">IK</span>
  <h1>الصفحة غير موجودة</h1>
  <p class="muted">الرابط الذي فتحته لم يعد موجودًا. <a href="index.html">عودة إلى الخدمات</a> · <a href="en/index.html">English</a></p>
</main>
</body>
</html>"""


def main():
    pages = {
        "index.html": index_page("ar"),
        "en/index.html": index_page("en"),
        "404.html": page_404(),
    }
    for s in SERVICES:
        pages["service-" + s["slug"] + ".html"] = service_page("ar", s)
        pages["en/service-" + s["slug"] + ".html"] = service_page("en", s)
    rng = __import__('re').compile('([0-9]+)' + chr(8211) + '([0-9]+)')
    for path, body in pages.items():
        body = rng.sub(lambda m: '<span dir="ltr">' + m.group(1) + '\u2013' + m.group(2) + '</span>', body)
        full = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True) if os.path.dirname(full) else None
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(body + "\n")
    print("wrote", len(pages), "pages")


if __name__ == "__main__":
    main()
