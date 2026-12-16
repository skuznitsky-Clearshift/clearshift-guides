# Builds csv-upload.html — "העלאת תשלומים בקובץ CSV" (Hebrew client guide).
import json, re, io, base64, os, sys
from PIL import Image, ImageDraw, ImageFilter
D = '/home/claude/csv'; L = '/home/claude/clearshift-guides/'
BOX = json.load(open(f'{D}/src/boxes.json'))
BOX['p_accounts'] = {'hl': [[653, 199, 737, 223], [175, 234, 278, 380]]}
BOX['p_cur'] = {'hl': [[746, 234, 802, 312]]}
BOX['p_menu'] = {'hl': [[226, 187, 429, 216]]}
BOX['p_file'] = {'hl': [[817, 356, 925, 389], [413, 389, 925, 433]]}
BOX['p_go'] = {'hl': [[593, 600, 654, 632]]}
CROP = {'p_accounts': (90, 140, 1168, 395), 'p_cur': (90, 140, 1168, 395), 'p_menu': (0, 0, 720, 235), 'p_file': (300, 240, 960, 450), 'p_go': (300, 330, 960, 637)}
SRC = {'p_cur': 'p_accounts', 'p_file': 'p_upload', 'p_go': 'p_upload'}
LTR = lambda s: f'<bdi dir="ltr">{s}</bdi>'
def chips(a): return '<div class="chips">' + ''.join(f'<span class="chip"><b>{i+1}</b>{t}</span>' for i, t in enumerate(a)) + '</div>'
def hero(k, t, p, c): return f'<div class="k">{k}</div><h1>{t}</h1><p>{p}</p>' + chips(c)
def end(items): return '<div class="k">סיימתם!</div><h1>לסיכום</h1>' + ''.join(f'<div class="li"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(items)) + '<p style="margin-top:14px">יש שאלה? הנציג שלכם בקלירשיפט זמין לעזור.</p>'
MOCK = 'מסכי האקסל בהדרכה הם המחשה עם נתוני דוגמה — אצלכם הם עשויים להיראות מעט שונה.'

def img(name, pad=150):
    b = BOX[name]; im = Image.open(f'{D}/src/{SRC.get(name, name)}.jpg').convert('RGB')
    sc = 2 if im.width < 1300 else 1
    if sc > 1: im = im.resize((im.width * sc, im.height * sc), Image.LANCZOS)
    hl = [[v * sc for v in x] for x in b['hl']]
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
    for x in hl: dr.rounded_rectangle([x[0]-6, x[1]-6, x[2]+6, x[3]+6], radius=14, outline=(255, 159, 28, 90), width=9)
    ov = ov.filter(ImageFilter.GaussianBlur(3)); dr = ImageDraw.Draw(ov)
    for x in hl: dr.rounded_rectangle([x[0]-2, x[1]-2, x[2]+2, x[3]+2], radius=12, outline=(255, 159, 28, 255), width=5)
    im.paste(ov, (0, 0), ov)
    if name in CROP: im = im.crop(tuple(v * sc for v in CROP[name]))
    if im.width > 1000: im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=84)
    return base64.b64encode(buf.getvalue()).decode()

def st(i, k, t, rows, say, tip=None): return dict(img=i, kick=k, title=t, rows=rows, tip=tip, say=say)
K1, K2, K3 = 'הכנת הקובץ', 'העלאה בפורטל', 'אם משהו לא עובד'
DL = '<a href="csv-template.csv" download="csv-template.csv" style="color:#0a7c86;font-weight:700">הורדת תבנית ריקה</a>'
STEPS = [
 dict(hero=hero('מדריך צעד אחר צעד · תשלומים', 'העלאת תשלומים בקובץ CSV — לכמה מוטבים בבת אחת',
   'במקום להקליד כל תשלום בנפרד, ממלאים קובץ אחד — שורה לכל תשלום — ומעלים אותו לפורטל. המוטבים צריכים להיות כבר מוגדרים אצלכם בפורטל.',
   [K1, K2, K3]),
   say='במדריך הזה נעלה כמה תשלומים בבת אחת, בקובץ CSV. במקום להקליד כל תשלום בנפרד, ממלאים קובץ אחד, שורה לכל תשלום, ומעלים אותו לפורטל. המוטבים צריכים להיות כבר מוגדרים אצלכם בפורטל.'),
 st('x_template', K1, 'פותחים את התבנית באקסל',
    ['את התבנית שולח לכם הנציג — עמודה <b>A</b> כבר מולאה עם מזהה החשבון שלכם', 'שורה 1 היא הכותרות — <b>לא משנים</b> ולא מזיזים עמודות', 'אין לכם תבנית? ' + DL + ', ובקשו מהנציג את מזהה החשבון לעמודה A'],
    'פותחים באקסל את התבנית שקיבלתם מהנציג. עמודה A כבר מולאה עם מזהה החשבון שלכם. שורה אחת היא שורת הכותרות, ולא משנים אותה ולא מזיזים עמודות.', MOCK),
 st('p_accounts', K1, 'מוציאים את רשימת המוטבים מהפורטל',
    ['בפורטל: <b>' + LTR('Settings') + '</b> ← <b>חשבונות בנק</b>', 'עמודת <b>מזהה חשבון בנק</b> — זה המספר שנכנס לקובץ', 'לוחצים <b>ייצוא לאקסל</b> — ומעתיקים משם את המזהים'],
    'עכשיו צריך את המזהה של כל מוטב. בפורטל נכנסים להגדרות, חשבונות בנק. בעמודה מזהה חשבון בנק נמצא המספר שנכנס לקובץ. לוחצים ייצוא לאקסל, ומעתיקים משם את המזהים.',
    'מעתיקים את המזהה בדיוק כמו שהוא, כולל אפסים בהתחלה.'),
 st('x_filled', K1, 'שורה לכל תשלום',
    ['<b>C</b> — מזהה חשבון הבנק של המוטב', '<b>D</b> — הסכום, <b>מספר בלבד</b>: בלי פסיקים, בלי סימן מטבע', '<b>F</b> — הערה למוטב <b>באנגלית</b>, חובה. למשל ' + LTR('INV 2008'), 'עמודות <b>E</b> ו־<b>G</b> נשארות ריקות'],
    'ממלאים שורה לכל תשלום. בעמודה C מזהה חשבון הבנק של המוטב. בעמודה D הסכום, מספר בלבד, בלי פסיקים ובלי סימן מטבע. בעמודה F הערה למוטב באנגלית, וזה חובה, למשל מספר החשבונית. ועמודות E ו G נשארות ריקות.', MOCK),
 st('p_cur', K1, 'מטבע התשלום — לפי המוטב',
    ['אין בקובץ עמודה למטבע התשלום', 'כל מוטב מקבל <b>במטבע של חשבון הבנק שלו</b> — כמו בעמודת מטבע ברשימה', 'אפשר לערבב בקובץ אחד מוטבים במטבעות שונים — המערכת מפצלת להזמנות נפרדות'],
    'שימו לב: אין בקובץ עמודה למטבע התשלום. כל מוטב מקבל במטבע של חשבון הבנק שלו, כמו שמופיע בעמודת המטבע ברשימה. אפשר לערבב בקובץ אחד מוטבים במטבעות שונים, והמערכת מפצלת אותם להזמנות נפרדות.',
    'רוצים לשלם למוטב במטבע אחר? צריך חשבון בנק נפרד שלו במטבע הזה.'),
 st('x_same', K1, 'A, B ו־H — זהים בכל השורות',
    ['<b>A</b> — מזהה החשבון שלכם, מהתבנית', '<b>B</b> — המטבע שממנו משלמים: <b>' + LTR('USD') + '</b> או <b>' + LTR('ILS') + '</b>', '<b>H</b> — <b>' + LTR('Net') + '</b>: המוטב מקבל את הסכום המלא, והעמלה עליכם. <b>' + LTR('Gross') + '</b>: העמלה יורדת מהסכום', 'מעתיקים את שלושתן לכל השורות — אותו ערך בדיוק'],
    'שלוש עמודות זהות בכל השורות. A, מזהה החשבון שלכם מהתבנית. B, המטבע שממנו משלמים, דולר או שקל. ו H, נט או גרוס. בנט המוטב מקבל את הסכום המלא והעמלה עליכם, ובגרוס העמלה יורדת מהסכום. מעתיקים את שלושתן לכל השורות, אותו ערך בדיוק.', MOCK),
 st('x_saveas', K1, 'שומרים כ־CSV',
    ['<b>קובץ</b> ← <b>שמירה בשם</b>', 'סוג הקובץ: <b>' + LTR('CSV') + ' (מופרד באמצעות פסיקים)</b>', 'לוחצים <b>שמור</b>. אם אקסל שואל על שמירת הפורמט — עונים כן'],
    'שומרים את הקובץ. קובץ, שמירה בשם, ובסוג הקובץ בוחרים CSV מופרד באמצעות פסיקים. לוחצים שמור, ואם אקסל שואל על שמירת הפורמט, עונים כן.',
    'שומרים קובץ CSV חדש בכל פעם — ואת התבנית המקורית משאירים נקייה לפעם הבאה.'),
 st('p_menu', K2, 'פותחים את מסך ההעלאה',
    ['בפורטל: <b>' + LTR('New Order') + '</b>', 'בוחרים <b>' + LTR('CSV Payment Upload') + '</b>'],
    'עוברים לפורטל. לוחצים ניו אורדר, ובוחרים סי אס וי פיימנט אפלוד.'),
 st('p_file', K2, 'בוחרים את הקובץ',
    ['לוחצים <b>בחירת קבצים</b> ובוחרים את קובץ ה־' + LTR('CSV'), 'שם הקובץ מופיע מתחת לכפתור', 'קובץ לא נכון? לוחצים <b>✖</b> ובוחרים שוב'],
    'לוחצים בחירת קבצים, ובוחרים את קובץ ה CSV ששמרתם. שם הקובץ מופיע מתחת לכפתור. בחרתם קובץ לא נכון? לוחצים על האיקס ובוחרים שוב.'),
 st('p_go', K2, 'מעלים',
    ['לוחצים <b>העלאה</b>', 'מחכים להודעה <b>הקובץ הועלה בהצלחה</b>', 'ההזמנות נוצרות — הזמנה לכל מטבע'],
    'לוחצים העלאה, ומחכים להודעה הקובץ הועלה בהצלחה. ההזמנות נוצרות, הזמנה לכל מטבע.',
    'הופיעה שגיאה? הקובץ לא נקלט ולא נוצרה שום הזמנה — מתקנים ומעלים שוב.'),
 st('x_notepad', K3, 'שגיאות נפוצות',
    ['הקובץ נשמר כאקסל רגיל ולא כ־' + LTR('CSV'), 'רווח או פסיק מיותר בתא — בודקים בפתיחת הקובץ ב־' + LTR('Notepad'), 'תא הסכום בפורמט כללי — משנים ל<b>מספר</b>', 'ערכים שונים ב־A, B או H בין השורות', 'לא הסתדר? הנציג שלכם בקלירשיפט יעזור'],
    'ואם משהו לא עובד, אלה השגיאות הנפוצות. הקובץ נשמר כאקסל רגיל ולא כ CSV. רווח או פסיק מיותר בתא, ואותם רואים כשפותחים את הקובץ בנוטפד, כמו כאן. תא הסכום בפורמט כללי, ומשנים אותו למספר. או ערכים שונים בעמודות A, B או H בין השורות. לא הסתדר? הנציג שלכם בקלירשיפט יעזור.', MOCK),
 dict(hero=end(['ממלאים שורה לכל תשלום: מזהה מוטב, סכום, הערה באנגלית', 'A, B ו־H זהים בכל השורות — ושומרים כ־' + LTR('CSV'), LTR('New Order') + ' ← ' + LTR('CSV Payment Upload') + ' ← בחירת קובץ ← העלאה', 'מטבע התשלום נקבע לפי חשבון הבנק של המוטב']),
   say='לסיכום: ממלאים שורה לכל תשלום, עם מזהה המוטב, הסכום והערה באנגלית. עמודות A, B ו H זהות בכל השורות, ושומרים כ CSV. בפורטל: ניו אורדר, סי אס וי פיימנט אפלוד, בוחרים את הקובץ ולוחצים העלאה. ומטבע התשלום נקבע לפי חשבון הבנק של המוטב. יש שאלה? הנציג שלכם בקלירשיפט זמין לעזור.'),
]
NAME, TITLE = 'csv-upload', 'העלאת תשלומים בקובץ CSV'
RX = r'((?:const|let) STEPS=)(\[[\s\S]*?\])(;\n(?:const|let) HERO=)(\{[\s\S]*?\})(;\n)'
WIP = '<div id="wip" style="position:fixed;top:0;left:0;right:0;z-index:60;background:#FFE8B3;color:#6b4a00;font:600 12.5px/1.2 system-ui,Arial;text-align:center;padding:5px 8px;direction:rtl">בבנייה · עדיין בלי קול</div><style>body{padding-top:26px!important}</style>'
HEONLY = '<style>#lang a[data-l]:not([data-l="he"]),#lang .lgt{display:none!important}</style>'
shell = open(L + 'world.html', encoding='utf-8').read(); m = re.search(RX, shell)
aj = L + NAME + '.a.json'; have = set(json.load(open(aj))) if os.path.exists(aj) else set()
steps, H, rec = [], {}, []
for i, s in enumerate(STEPS):
    o = {'ak': f'{NAME}:{i}'}
    if 'hero' in s: o['kind'] = 'hero'; H[str(i)] = s['hero']
    else: o.update(kind='step', img=img(s['img']), kick=s['kick'], title=s['title'], rows=s['rows'], tip=s['tip'])
    steps.append(o); rec.append([f'cs-he-{NAME}-{i}', s['say']])
full = all(f'{NAME}:{i}' in have for i in range(len(steps)))
t = shell[:m.start()] + m.group(1) + json.dumps(steps, ensure_ascii=False) + m.group(3) + json.dumps(H, ensure_ascii=False) + m.group(5) + shell[m.end():]
t = re.sub(r'const F=\{[^}]*\};', 'const F={};', t, count=1)
t = re.sub(r'<script src="pip\.js[^"]*"></script>', '', t)
t = re.sub(r'<title>[^<]*</title>', '<title>קלירשיפט: ' + TITLE + '</title>', t, count=1)
t = re.sub(r'(<body[^>]*>)', lambda mm: mm.group(1) + ('' if full else WIP) + HEONLY, t, count=1)
open(L + NAME + '.html', 'w', encoding='utf-8').write(t)
json.dump(rec, open(f'{D}/rec_he_csv.json', 'w'), ensure_ascii=False)
print(NAME, len(steps), 'steps', len(t) // 1024, 'KB', 'FULL' if full else 'wip', len(rec), 'clips')
