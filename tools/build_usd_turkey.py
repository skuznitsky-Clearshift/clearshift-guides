#!/usr/bin/env python3
"""Builds the Turkey version of the USD-to-USD guide (he + ar) from usd-usd.html / usd-usd-ar.html,
and adds it to library.html, login.html and login-ar.html (to=usdusdturkey).
Reuses the usd-usd narration (usd-usd.a.json / usd-usd-ar.a.json) - no new recordings needed.
Run from the repo root: python3 tools/build_usd_turkey.py   (idempotent)"""
import re, sys

def sub1(s, old, new, what):
    if old not in s:
        sys.exit('not found: ' + what)
    return s.replace(old, new, 1)

# ---------- Hebrew ----------
s = open('usd-usd.html', encoding='utf-8').read()
s = sub1(s, '<title>קלירשיפט: תשלום לספק בחו"ל באותו מטבע — דולר לדולר</title>',
         '<title>קלירשיפט: תשלום לספק בטורקיה בדולרים — דולר לדולר</title>', 'he title')
s = sub1(s, '<h1>תשלום לספק בחו\\"ל באותו מטבע — דולר לדולר</h1><p>יש לכם דולרים, והספק מקבל דולרים',
         '<h1>תשלום לספק בטורקיה בדולרים — דולר לדולר</h1><p>יש לכם דולרים, והספק בטורקיה מקבל דולרים', 'he hero')
s = sub1(s, 'בוחרים את חשבון <b>הספק שלכם בחו\\"ל</b>', 'בוחרים את חשבון <b>הספק שלכם בטורקיה</b>', 'he bank row')
s = sub1(s, 'ב<b>\\"הערה למוטב\\"</b> אפשר להכניס מספר חשבונית — בדוגמה <bdi dir=\\"ltr\\">INV 1234</bdi>"], "tip": null, "ak": "usd-usd:4"',
         'ב<b>\\"הערה למוטב\\"</b> כותבים את <b>שם החברה הירדנית הרלוונטית</b> או את <b>מספר החשבונית</b> של הספק — בדוגמה <bdi dir=\\"ltr\\">INV 1234</bdi>"], '
         '"tip": "חשוב בתשלום לטורקיה: בהערה למוטב חייבים לכתוב את שם החברה הירדנית הרלוונטית, או את מספר החשבונית של הספק.", "ak": "usd-usd:4"', 'he note row')
s = sub1(s, '"dest": "שם הספק שלכם"', '"dest": "שם הספק שלכם בטורקיה"', 'he wa dest')
s = sub1(s, 'התשלום לספק יוצא אחרי <b>מימון מלא</b>', 'התשלום לספק בטורקיה יוצא אחרי <b>מימון מלא</b>', 'he funding')
s = sub1(s, 'והתשלום יוצא לספק</span>', 'והתשלום יוצא לספק בטורקיה</span>', 'he summary')
# language chooser: Hebrew + Arabic only (like the other Turkey guides)
s = sub1(s, 'const F={"ar": "usd-usd-ar.html", "en": "usd-usd-en.html", "fr": "usd-usd-fr.html"}',
         'const F={"ar": "usd-usd-turkey-ar.html"}', 'he chooser map')
s = re.sub(r' · <span lang="en">Choose a language</span>', '', s)
s = s.replace('<div class="lgt"><span lang="en">Choose a language</span> · <span lang="ar">اختاروا اللغة</span> · <span lang="fr">Choisissez la langue</span></div>',
              '<div class="lgt"><span lang="ar">اختاروا اللغة</span></div>')
s = s.replace('<a role="button" data-l="en" lang="en">English</a>', '').replace('<a role="button" data-l="fr" lang="fr">Français</a>', '')
open('usd-usd-turkey.html', 'w', encoding='utf-8').write(s)

# ---------- Arabic ----------
a = open('usd-usd-ar.html', encoding='utf-8').read()
a = sub1(a, '<title>دليل كليرشيفت: الدفع لمورّد في الخارج بنفس العملة — دولار إلى دولار</title>',
         '<title>دليل كليرشيفت: الدفع لمورّد في تركيا بالدولار — دولار إلى دولار</title>', 'ar title')
a = sub1(a, '<h1>الدفع لمورّد في الخارج بنفس العملة — دولار إلى دولار</h1><p>لديكم دولارات، والمورّد يستلم دولارات',
         '<h1>الدفع لمورّد في تركيا بالدولار — دولار إلى دولار</h1><p>لديكم دولارات، والمورّد في تركيا يستلم دولارات', 'ar hero')
a = sub1(a, 'نختار حساب <b>مورّدكم في الخارج</b>', 'نختار حساب <b>مورّدكم في تركيا</b>', 'ar bank row')
a = sub1(a, '(ملاحظة للمستفيد) يمكن إدخال رقم فاتورة — في المثال <bdi dir=\\"ltr\\">INV 1234</bdi>"], "tip": null, "ak": "usd-usd-ar:4"',
         '(ملاحظة للمستفيد) نكتب <b>اسم الشركة الأردنية ذات الصلة</b> أو <b>رقم فاتورة</b> المورّد — في المثال <bdi dir=\\"ltr\\">INV 1234</bdi>"], '
         '"tip": "مهم في الدفع إلى تركيا: في الملاحظة للمستفيد يجب كتابة اسم الشركة الأردنية ذات الصلة، أو رقم فاتورة المورّد.", "ak": "usd-usd-ar:4"', 'ar note row')
a = sub1(a, 'الدفع للمورّد يخرج بعد <b>تمويل كامل</b>', 'الدفع للمورّد في تركيا يخرج بعد <b>تمويل كامل</b>', 'ar funding')
open('usd-usd-turkey-ar.html', 'w', encoding='utf-8').write(a)

# ---------- login chaining (to=usdusdturkey) ----------
for f, label in [('login.html', 'למדריך: תשלום לספק בטורקיה בדולרים ↖'),
                 ('login-ar.html', 'إلى الدليل: الدفع لمورّد في تركيا بالدولار ↖')]:
    t = open(f, encoding='utf-8').read()
    target = 'usd-usd-turkey.html' if f == 'login.html' else 'usd-usd-turkey-ar.html'
    if '"uut"' not in t:
        t = sub1(t, 'const NEXT={', 'const NEXT={"uut": ["%s", "%s"], ' % (target, label), f + ' NEXT')
    if "usdusdturkey:'uut'" not in t:
        t = t.replace("usdusd:'uu',", "usdusd:'uu',usdusdturkey:'uut',")
    open(f, 'w', encoding='utf-8').write(t)

# ---------- library ----------
L = open('library.html', encoding='utf-8').read()
B = 'https://skuznitsky-clearshift.github.io/clearshift-guides/'
def row(title, msg, url):
    return ('<div class="row"><div class="num">0</div><div class="tx"><div class="t">%s</div><div class="chips">'
            '<span class="chip">עברית</span><span class="chip">ערבית</span></div></div><div class="act">'
            '<button class="cp" data-m="%s" data-u="%s">העתק קישור</button><a class="op" href="%s" target="_blank" rel="noopener">פתיחה</a></div></div>\n'
            % (title, msg, url, url))
if 'usd-usd-turkey.html' not in L:
    p0 = row('שם משתמש סיסמה + תשלום <mark class="tr">לטורקיה</mark> באותו מטבע (דולר לדולר)',
             'הנה קישור למדריך קצר לשימוש בקלירשיפט, יצירת סיסמה + תשלום לספק בטורקיה בדולרים (דולר לדולר):',
             B + 'login.html?to=usdusdturkey')
    p1 = row('תשלום <mark class="tr">לטורקיה</mark> באותו מטבע (דולר לדולר)',
             'הנה קישור למדריך קצר לשימוש בקלירשיפט, תשלום לספק בטורקיה בדולרים (דולר לדולר):',
             B + 'usd-usd-turkey.html')
    # insert right after the Turkey SPOT row (row 3) in each pane
    i0 = L.index('login.html?to=turkeyspot'); i0 = L.index('</div></div>\n', i0) + len('</div></div>\n')
    L = L[:i0] + p0 + L[i0:]
    i1 = L.index(B + 'turkey-spot.html'); i1 = L.index('</div></div>\n', i1) + len('</div></div>\n')
    L = L[:i1] + p1 + L[i1:]
    # renumber rows inside every group
    def renum(m):
        n = [0]
        def r(mm):
            n[0] += 1
            return '<div class="num">%d</div>' % n[0]
        return re.sub(r'<div class="num">\d+</div>', r, m.group(0))
    L = re.sub(r'<div class="group">.*?\n</div>\n', renum, L, flags=re.S)
    open('library.html', 'w', encoding='utf-8').write(L)
print('ok')
