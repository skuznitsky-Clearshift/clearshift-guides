# Builds deal-realestate.html — "Deals: חשבון נאמנות לגיוס השקעה בנדל"ן" (Hebrew guide, no narration yet).
# Source: Sapir's mail "קלירשיפט - הסבר כללי על מודל ה Deals" (19.02.2025) + its 3 screenshots (demo account).
# Fee wording per Sapir 20.12.2026: 0.5% / 180 ILS minimum, PLUS VAT (the mail said "including").
import json, re, io, base64, os, sys
from PIL import Image, ImageDraw, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deal_src')
L = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
NAME = 'deal-realestate'
TITLE = 'Deals — חשבון נאמנות לגיוס השקעה בנדל"ן'
LTR = lambda s: f'<bdi dir="ltr">{s}</bdi>'
# name: (source file, crop box or None, highlight boxes) — all in source pixels
IMG = {
 'deals':    ('deals.png', (560, 225, 1330, 470), [[611, 283, 1281, 445]]),
 'card':     ('deals.png', (180, 485, 1100, 800), [[195, 502, 478, 788]]),
 'open':     ('deal.png',  (190, 208, 1110, 330), [[264, 224, 808, 264]]),
 'investor': ('deal.png',  (900, 497, 1860, 620),  [[1166, 509, 1357, 548]]),
 'order':    ('deal.png',  (40, 497, 1000, 620),  [[434, 509, 696, 548]]),
 'status':   ('deal.png',  (900, 497, 1860, 620),  [[1405, 562, 1672, 606]]),
 'fund':     ('mail.png',  (0, 215, 514, 445),    [[12, 318, 440, 392]]),
 'rate':     ('mail.png',  (0, 215, 514, 545),    [[12, 272, 425, 302], [12, 518, 205, 542]]),
 'mail':     ('mail.png',  (0, 0, 514, 330),                  [[112, 44, 322, 66]]),
}
def img(name):
    f, crop, hls = IMG[name]; im = Image.open(f'{D}/{f}').convert('RGB')
    sc = 2 if im.width < 1300 else 1
    if sc > 1: im = im.resize((im.width * sc, im.height * sc), Image.LANCZOS)
    hl = [[v * sc for v in x] for x in hls]
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
    for x in hl: dr.rounded_rectangle([x[0]-6, x[1]-6, x[2]+6, x[3]+6], radius=14, outline=(255, 159, 28, 90), width=9)
    ov = ov.filter(ImageFilter.GaussianBlur(3)); dr = ImageDraw.Draw(ov)
    for x in hl: dr.rounded_rectangle([x[0]-2, x[1]-2, x[2]+2, x[3]+2], radius=12, outline=(255, 159, 28, 255), width=5)
    im.paste(ov, (0, 0), ov)
    if crop: im = im.crop(tuple(v * sc for v in crop))
    if im.width > 1000: im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=86)
    return base64.b64encode(buf.getvalue()).decode()

def chips(a): return '<div class="chips">' + ''.join(f'<span class="chip"><b>{i+1}</b>{t}</span>' for i, t in enumerate(a)) + '</div>'
def hero(k, t, p, c): return f'<div class="k">{k}</div><h1>{t}</h1><p>{p}</p>' + chips(c)
def end(items): return '<div class="k">זהו!</div><h1>לסיכום</h1>' + ''.join(f'<div class="li"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(items)) + '<p style="margin-top:14px">יש שאלה? הנציג שלכם בקלירשיפט זמין לעזור.</p>'
def st(i, k, t, rows, say, tip=None): return dict(img=i, kick=k, title=t, rows=rows, tip=tip, say=say)

K1, K2, K3 = 'הקמה בפורטל', 'העברת הכסף', 'המרה ועמלה'
DEMO = 'המסכים צולמו בחשבון הדגמה — אצלכם יופיעו ה־' + LTR('Deals') + ' והמשקיעים שלכם.'
FEE = '<b>0.5%</b> מהסכום או <b>180 ₪</b> — הגבוה מביניהם, <b>בתוספת מע"מ</b>'
STEPS = [
 dict(hero=hero('מדריך צעד אחר צעד · ' + LTR('Deals'), 'חשבון נאמנות לגיוס השקעה בנדל"ן',
   'כך מנהלים בפורטל קלירשיפט גיוס כספים ממשקיעים: הנאמן מקים כל משקיע, המשקיע מעביר שקלים, וקלירשיפט ממירה למט"ח — ישר ליתרה בחשבון הנאמנות.',
   [K1, K2, K3]),
   say='במדריך הזה נראה איך מנהלים בפורטל קלירשיפט גיוס כספים ממשקיעים לעסקת נדל"ן. הנאמן מקים כל משקיע, המשקיע מעביר שקלים, וקלירשיפט ממירה אותם למטבע חוץ, ישר ליתרה בחשבון הנאמנות.'),
 st('deals', K1, 'מסך ה־Deals — כל הגיוסים במקום אחד',
    ['בפורטל: <b>' + LTR('New Order') + '</b> ← <b>' + LTR('Deal') + '</b>', 'למעלה: כמה ' + LTR('Deals') + ' יש בסך הכול, כמה <b>הושלמו</b> וכמה <b>עדיין פתוחים</b>', 'בשורת <b>' + LTR('Search Deal') + '</b> מחפשים ' + LTR('Deal') + ' לפי שם או מספר'],
    'נכנסים בפורטל לניו אורדר, ובוחרים דיל. זה המסך שמרכז את כל הגיוסים שלכם. למעלה רואים כמה דילים יש בסך הכול, כמה הושלמו וכמה עדיין פתוחים. ובשורת החיפוש אפשר למצוא דיל לפי שם או מספר.', DEMO),
 st('card', K1, 'כרטיס לכל Deal',
    ['כל כרטיס הוא עסקה אחת — עם המספר, השם והמטבע שלה', '<b>' + LTR('Number of Orders') + '</b> — כמה הזמנות של משקיעים יש בעסקה', '<b>' + LTR('Total Funded') + '</b> / <b>' + LTR('Partially Funded') + '</b> / <b>' + LTR('UnFunded') + '</b> — כמה מומנו במלואן, חלקית, או עדיין לא', 'לוחצים על הכרטיס כדי להיכנס ל־' + LTR('Deal')],
    'כל כרטיס הוא עסקה אחת, עם המספר, השם והמטבע שלה. בכרטיס רואים כמה הזמנות של משקיעים יש בעסקה, וכמה מהן מומנו במלואן, מומנו חלקית, או עדיין לא מומנו. לוחצים על הכרטיס כדי להיכנס לדיל.'),
 st('open', K1, 'בתוך ה־Deal',
    ['למעלה מופיעים שם ה־' + LTR('Deal') + ' ותאריך היצירה שלו', 'כל עוד לא הוקמו משקיעים — כתוב שה־' + LTR('Deal') + ' ריק', 'בחץ שליד השם עוברים ל־' + LTR('Deal') + ' אחר'],
    'בתוך הדיל מופיעים למעלה השם שלו ותאריך היצירה. כל עוד לא הוקמו משקיעים, כתוב שהדיל ריק. ובחץ שליד השם אפשר לעבור לדיל אחר.'),
 st('investor', K1, 'מקימים משקיע',
    ['לוחצים <b>' + LTR('Add new investor') + '</b>', 'מעלים: <b>דרכון או רישיון נהיגה</b> בתוקף', '<b>אישור ניהול חשבון בנק</b> של המשקיע', '<b>חוזה השקעה חתום</b>', 'ומזינים את <b>כתובת המייל</b> של המשקיע'],
    'עכשיו מקימים את המשקיע. לוחצים אד ניו אינווסטור. מעלים דרכון או רישיון נהיגה בתוקף, אישור ניהול חשבון בנק של המשקיע, וחוזה השקעה חתום. ומזינים את כתובת המייל של המשקיע.',
    'המשקיע צריך להעביר את הכסף <b>מחשבון הבנק שהוקם כאן</b> — כך ההעברה מזוהה ומשויכת אליו מיד.'),
 st('order', K1, 'פותחים הזמנה למשקיע',
    ['לוחצים <b>' + LTR('Add new order for investor') + '</b>', 'בוחרים את המשקיע ומזינים את <b>הסכום הנדרש במט"ח</b>', 'המערכת מציגה <b>סכום מומלץ למימון</b> בשקלים — את הסכום הזה מעבירים למשקיע'],
    'אחרי שהמשקיע הוקם, פותחים לו הזמנה. לוחצים אד ניו אורדר פור אינווסטור, בוחרים את המשקיע, ומזינים את הסכום הנדרש במטבע חוץ. המערכת מציגה סכום מומלץ למימון בשקלים, ואת הסכום הזה מעבירים למשקיע.'),
 st('fund', K2, 'המשקיע מעביר שקלים',
    ['הסכום המומלץ = הסכום לפי <b>השער הרציף + 2%</b>', 'למה יותר? השער הסופי עוד לא נקבע — זו <b>כרית ביטחון</b> שמכסה תנודות בשער ואת העמלה', 'המשקיע מעביר את הסכום ל<b>קלירשיפט ישראל בע"מ</b>', 'מה שנשאר — <b>חוזר למשקיע</b> אחרי ההמרה'],
    'עכשיו תור המשקיע. הסכום המומלץ למימון מחושב לפי השער הרציף, בתוספת שני אחוזים. למה יותר? כי השער הסופי עוד לא נקבע, וזו כרית ביטחון שמכסה תנודות בשער ואת העמלה. המשקיע מעביר את הסכום לקלירשיפט ישראל בעירבון מוגבל, ומה שנשאר חוזר אליו אחרי ההמרה.',
    'ההמרה לא מתבצעת עד שהמימון מתקבל במלואו.'),
 st('status', K2, 'עוקבים אחרי המימון',
    ['ברשימת <b>' + LTR('Existing Investors') + '</b> מופיע כל משקיע שהוקם', 'בעמודת <b>' + LTR('Orders') + '</b>: ' + LTR('Total') + ' — כל ההזמנות, <b style="color:#e08a00;white-space:nowrap">' + LTR('Partially funded') + '</b> — מומנו חלקית, <b style="color:#d92d20;white-space:nowrap">' + LTR('Not Funded') + '</b> — עדיין לא מומנו', 'בתפריט <b>' + LTR('All') + '</b> מסננים לפי מצב המימון'],
    'בחזרה בפורטל, ברשימת המשקיעים הקיימים מופיע כל משקיע שהוקם. בעמודת ההזמנות רואים את כל ההזמנות שלו, כמה מומנו חלקית, וכמה עדיין לא מומנו. ובתפריט שמשמאל אפשר לסנן לפי מצב המימון.'),
 st('rate', K3, 'ההמרה והעמלה',
    ['כסף שנכנס במהלך יום העסקים מומר לפי <b>השער היציג של בנק ישראל ביום למחרת</b>', 'העמלה נגבית <b>פעם אחת</b>, בכניסת הכסף מהמשקיע: ' + FEE, 'סכום ההשקעה עובר ל<b>יתרת המט"ח בחשבון הנאמנות</b>', 'יתרת השקלים <b>חוזרת למשקיע</b> בהעברה בנקאית (מס"ב)'],
    'ומה קורה עם הכסף? כסף שנכנס במהלך יום העסקים מומר לפי השער היציג של בנק ישראל, ביום למחרת. העמלה נגבית פעם אחת, בכניסת הכסף מהמשקיע: חצי אחוז מהסכום, או מאה ושמונים שקלים, הגבוה מביניהם, בתוספת מע"מ. סכום ההשקעה עובר ליתרת המטבע הזר בחשבון הנאמנות, ויתרת השקלים חוזרת למשקיע בהעברה בנקאית.',
    'הסכומים בצילום הם דוגמה בלבד.'),
 st('mail', K3, 'המיילים שנשלחים בדרך',
    ['כל מייל נשלח <b>גם לנאמן וגם למשקיע</b>', '<b>אישור קבלת כספים</b> — ברגע שזוהה הכסף שהמשקיע העביר', '<b>אישור ביצוע המרה</b> — אחרי פרסום השער היציג, ביום למחרת: השער, העמלה והיתרה שחוזרת למשקיע'],
    'לאורך הדרך נשלחים שני מיילים, גם לנאמן וגם למשקיע. הראשון, אישור קבלת כספים, נשלח ברגע שזיהינו את הכסף שהמשקיע העביר. השני, אישור ביצוע המרה, נשלח אחרי פרסום השער היציג ביום למחרת, ובו פירוט השער, העמלה, והיתרה שחוזרת למשקיע.',
    'בצילום: מייל לדוגמה, בלי פרטי לקוח.'),
 dict(hero=end(['מקימים את המשקיע ב־' + LTR('Deal') + ': תעודה מזהה, אישור ניהול חשבון, חוזה השקעה ומייל', 'פותחים לו הזמנה בסכום המט"ח — ומקבלים סכום מומלץ למימון בשקלים', 'המשקיע מעביר לקלירשיפט ישראל בע"מ, וההמרה בשער היציג של יום המחרת', 'עמלה אחת: 0.5% או 180 ₪, הגבוה מביניהם, בתוספת מע"מ — והעודף חוזר למשקיע']),
   say='לסיכום: מקימים את המשקיע בדיל, עם תעודה מזהה, אישור ניהול חשבון, חוזה השקעה ומייל. פותחים לו הזמנה בסכום המטבע הזר, ומקבלים סכום מומלץ למימון בשקלים. המשקיע מעביר לקלירשיפט ישראל, וההמרה מתבצעת בשער היציג של יום המחרת. העמלה נגבית פעם אחת: חצי אחוז או מאה ושמונים שקלים, הגבוה מביניהם, בתוספת מע"מ, והעודף חוזר למשקיע. יש שאלה? הנציג שלכם בקלירשיפט זמין לעזור.'),
]
RX = r'((?:const|let) STEPS=)(\[[\s\S]*?\])(;\n(?:const|let) HERO=)(\{[\s\S]*?\})(;\n)'
WIPS = lambda t: f'<div id="wip" style="position:fixed;top:0;left:0;right:0;z-index:60;background:#FFE8B3;color:#6b4a00;font:600 12.5px/1.2 system-ui,Arial;text-align:center;padding:5px 8px">{t}</div><style>body{{padding-top:26px!important}}</style>'
HEONLY = '<style>#lang a[data-l]:not([data-l="he"]),#lang .lgt{display:none!important}</style>'
def build():
    shell = open(L + 'world.html', encoding='utf-8').read(); m = re.search(RX, shell)
    aj = L + NAME + '.a.json'; have = set(json.load(open(aj))) if os.path.exists(aj) else set()
    steps, H, rec = [], {}, []
    for i, s in enumerate(STEPS):
        o = {'ak': f'{NAME}:{i}'}
        if 'hero' in s: o['kind'] = 'hero'; H[str(len(steps))] = s['hero']
        else: o.update(kind='step', img=img(s['img']), kick=s['kick'], title=s['title'], rows=s['rows'], tip=s['tip'])
        steps.append(o); rec.append([f'cs-he-{NAME}-{i}', s['say']])
    full = all(o['ak'] in have for o in steps)
    t = shell[:m.start()] + m.group(1) + json.dumps(steps, ensure_ascii=False) + m.group(3) + json.dumps(H, ensure_ascii=False) + m.group(5) + shell[m.end():]
    t, n = re.subn(r'const F=\{[^}]*\};?', 'const F={};', t, count=1); assert n
    t = re.sub(r'<script src="pip\.js[^"]*"></script>', '', t)
    t = re.sub(r'<title>[^<]*</title>', '<title>קלירשיפט: ' + TITLE + '</title>', t, count=1)
    wip = '' if full else WIPS('בבנייה · עדיין בלי קול')
    t = re.sub(r'(<body[^>]*>)', lambda mm: mm.group(1) + wip + HEONLY, t, count=1)
    open(L + NAME + '.html', 'w', encoding='utf-8').write(t)
    os.makedirs(D, exist_ok=True); json.dump(rec, open(f'{D}/rec_he_deal.json', 'w'), ensure_ascii=False, indent=1)
    print(NAME, len(steps), 'steps', len(t) // 1024, 'KB', 'FULL' if full else 'wip')
if __name__ == '__main__': build()
