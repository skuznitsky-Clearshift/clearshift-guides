# Builds csv-upload.html — "העלאת תשלומים בקובץ CSV" (Hebrew client guide).
import json, re, io, base64, os, sys
from PIL import Image, ImageDraw, ImageFilter
D = '/home/claude/csv'; L = '/home/claude/clearshift-guides/'
BOX = json.load(open(f'{D}/src/boxes.json'))
BOX['p_accounts'] = {'hl': [[653, 199, 737, 223], [175, 234, 278, 380]]}
BOX['p_cur'] = {'hl': [[746, 234, 802, 312]]}
BOX['p_fund'] = {'hl': [[175, 234, 278, 380]]}
BOX['p_menu'] = {'hl': [[226, 187, 429, 216]]}
BOX['p_file'] = {'hl': [[817, 356, 925, 389], [413, 389, 925, 433]]}
BOX['p_go'] = {'hl': [[593, 600, 654, 632]]}
CROP = {'p_accounts': (90, 140, 1168, 395), 'p_cur': (90, 140, 1168, 395), 'p_fund': (90, 140, 1168, 395), 'p_menu': (0, 0, 720, 235), 'p_file': (300, 240, 960, 450), 'p_go': (300, 330, 960, 637)}
for _k in ('template','filled','same','saveas','notepad'): pass
SRC = {'p_cur': 'p_accounts', 'p_fund': 'p_accounts', 'p_file': 'p_upload', 'p_go': 'p_upload'}
LTR = lambda s: f'<bdi dir="ltr">{s}</bdi>'
def chips(a): return '<div class="chips">' + ''.join(f'<span class="chip"><b>{i+1}</b>{t}</span>' for i, t in enumerate(a)) + '</div>'
def hero(k, t, p, c): return f'<div class="k">{k}</div><h1>{t}</h1><p>{p}</p>' + chips(c)
def end(items, en=False): return ('<div class="k">All done!</div><h1>To sum up</h1>' if en else '<div class="k">סיימתם!</div><h1>לסיכום</h1>') + ''.join(f'<div class="li"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(items)) + '<p style="margin-top:14px">' + ('Any questions? Your Clearshift representative is happy to help.' if en else 'יש שאלה? הנציג שלכם בקלירשיפט זמין לעזור.') + '</p>'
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
HE = lambda t: f'<bdi dir="rtl" lang="he">{t}</bdi>'
# ---------------- Hebrew ----------------
K1, K2, K3 = 'הכנת הקובץ', 'העלאה בפורטל', 'אם משהו לא עובד'
MOCK = 'מסכי האקסל בהדרכה הם המחשה עם נתוני דוגמה — אצלכם הם עשויים להיראות מעט שונה.'
DL = '<a href="csv-template.csv" download="csv-template.csv" style="color:#0a7c86;font-weight:700">הורדת תבנית ריקה</a>'
STEPS_HE = [
 dict(hero=hero('מדריך צעד אחר צעד · תשלומים', 'העלאת תשלומים בקובץ CSV — לכמה מוטבים בבת אחת',
   'במקום להקליד כל תשלום בנפרד, ממלאים קובץ אחד — שורה לכל תשלום — ומעלים אותו לפורטל. המוטבים צריכים להיות כבר מוגדרים אצלכם בפורטל.',
   [K1, K2, K3]),
   say='במדריך הזה נעלה כמה תשלומים בבת אחת, בקובץ CSV. במקום להקליד כל תשלום בנפרד, ממלאים קובץ אחד, שורה לכל תשלום, ומעלים אותו לפורטל. המוטבים צריכים להיות כבר מוגדרים אצלכם בפורטל.'),
 st('x_template', K1, 'פותחים את התבנית באקסל',
    ['את התבנית שולח לכם הנציג — עמודה <b>A</b> כבר מולאה עם מזהה החשבון שלכם בקלירשיפט', 'שורה 1 היא הכותרות — <b>לא משנים</b> ולא מזיזים עמודות', 'אין לכם תבנית? ' + DL + ', ובקשו מהנציג את מזהה החשבון לעמודה A'],
    'פותחים באקסל את התבנית שקיבלתם מהנציג. עמודה A כבר מולאה עם מזהה החשבון שלכם. שורה אחת היא שורת הכותרות, ולא משנים אותה ולא מזיזים עמודות.', MOCK),
 st('p_accounts', K1, 'מוציאים את רשימת המוטבים מהפורטל',
    ['בפורטל: <b>' + LTR('Settings') + '</b> ← <b>' + LTR('Bank Accounts') + '</b>', 'עמודת <b>מזהה חשבון בנק</b> — זה המספר שנכנס לקובץ', 'לוחצים <b>ייצוא לאקסל</b> — ומעתיקים משם את המזהים'],
    'עכשיו צריך את המזהה של כל מוטב. בפורטל נכנסים להגדרות, חשבונות בנק. בעמודה מזהה חשבון בנק נמצא המספר שנכנס לקובץ. לוחצים ייצוא לאקסל, ומעתיקים משם את המזהים.',
    'מעתיקים את המזהה בדיוק כמו שהוא, כולל אפסים בהתחלה.'),
 st('x_filled', K1, 'שורה לכל תשלום',
    ['<b>C</b> — מזהה חשבון הבנק של המוטב', '<b>D</b> — הסכום, <b>מספר בלבד</b>: בלי פסיקים, בלי סימן מטבע', '<b>F</b> — הערה למוטב, <b>לא חובה</b>. אם כותבים — רק אותיות באנגלית ומספרים, למשל ' + LTR('INV 2008'), 'עמודות <b>E</b> ו־<b>G</b> נשארות ריקות'],
    'ממלאים שורה לכל תשלום. בעמודה C מזהה חשבון הבנק של המוטב. בעמודה D הסכום, מספר בלבד, בלי פסיקים ובלי סימן מטבע. בעמודה F אפשר לכתוב הערה למוטב, וזה לא חובה. אם כותבים, רק באותיות באנגלית ובמספרים, למשל מספר החשבונית. ועמודות E ו G נשארות ריקות. ואם המזהה מתחיל באפסים, מגדירים את עמודה C כטקסט לפני שמדביקים, אחרת אקסל מוחק אותם.',
    'המזהה מתחיל באפסים? מגדירים את עמודה C כ<b>טקסט</b> לפני ההדבקה — אחרת אקסל מוחק אותם.'),
 st('p_cur', K1, 'מטבע התשלום — לפי המוטב',
    ['אין בקובץ עמודה למטבע התשלום', 'כל מוטב מקבל <b>במטבע של חשבון הבנק שלו</b> — כמו בעמודת מטבע ברשימה', 'אפשר לערבב בקובץ אחד מוטבים במטבעות שונים — המערכת מפצלת להזמנות נפרדות'],
    'שימו לב: אין בקובץ עמודה למטבע התשלום. כל מוטב מקבל במטבע של חשבון הבנק שלו, כמו שמופיע בעמודת המטבע ברשימה. אפשר לערבב בקובץ אחד מוטבים במטבעות שונים, והמערכת מפצלת אותם להזמנות נפרדות.',
    'רוצים לשלם למוטב במטבע אחר? צריך חשבון בנק נפרד שלו במטבע הזה.'),
 dict(st('p_fund', K1, 'עמודה A — מאיפה מגיע המימון',
    ['הכסף <b>כבר ביתרה</b> שלכם בקלירשיפט? בעמודה A נשאר <b>מזהה החשבון</b> שבתבנית', 'המימון <b>יגיע מחשבון הבנק</b> שלכם? בעמודה A כותבים את <b>מזהה חשבון הבנק</b> שממנו תעבירו את הכסף', 'את המזהה הזה מוצאים באותו עמוד — <b>חשבונות בנק</b>, בעמודת מזהה חשבון בנק'],
    'עמודה A קובעת מאיפה מגיע המימון. אם הכסף כבר נמצא ביתרה שלכם בקלירשיפט, משאירים בעמודה A את מזהה החשבון שבתבנית. ואם המימון יגיע בהמשך מחשבון הבנק שלכם, כותבים בעמודה A את המזהה של חשבון הבנק שממנו תעבירו את הכסף. את המזהה הזה מוצאים באותו עמוד, חשבונות בנק, בעמודה מזהה חשבון בנק.', 'מקור מימון אחד לכל הקובץ — או היתרה, או חשבון בנק אחד.'), ak=12),
 st('x_same', K1, 'A, B ו־H — זהים בכל השורות',
    ['<b>A</b> — מזהה המימון, כמו בשלב הקודם', '<b>B</b> — המטבע שממנו משלמים: <b>' + LTR('USD') + '</b> או <b>' + LTR('ILS') + '</b>', '<b>H</b> — <b>' + LTR('Net') + '</b>: המוטב מקבל את הסכום המלא, והעמלה עליכם. <b>' + LTR('Gross') + '</b>: העמלה יורדת מהסכום', 'מעתיקים את שלושתן לכל השורות — אותו ערך בדיוק'],
    'שלוש עמודות זהות בכל השורות. A, מזהה המימון שבחרתם. B, המטבע שממנו משלמים, דולר או שקל. ו H, נט או גרוס. בנט המוטב מקבל את הסכום המלא והעמלה עליכם, ובגרוס העמלה יורדת מהסכום. מעתיקים את שלושתן לכל השורות, אותו ערך בדיוק.'),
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
    ['לפני שמעלים — מבט אחרון על הסכומים והמוטבים בקובץ', 'לוחצים <b>העלאה</b>', 'מחכים להודעה <b>הקובץ הועלה בהצלחה</b> — ההזמנות נוצרות, הזמנה לכל מטבע'],
    'לפני שמעלים, מבט אחרון על הסכומים והמוטבים בקובץ. לוחצים העלאה, ומחכים להודעה הקובץ הועלה בהצלחה. ההזמנות נוצרות, הזמנה לכל מטבע.',
    'הופיעה שגיאה? הקובץ לא נקלט ולא נוצרה שום הזמנה — מתקנים ומעלים שוב.'),
 dict(copy=10, over={'kick': K2}),
 dict(copy=12, over={'kick': K2}),
 st('x_notepad', K3, 'שגיאות נפוצות',
    ['הקובץ נשמר כאקסל רגיל ולא כ־' + LTR('CSV'), 'רווח או פסיק מיותר בתא — רואים אותו כשפותחים את הקובץ ב־' + LTR('Notepad') + ': לחיצה ימנית על הקובץ ← פתח באמצעות', 'תא הסכום בפורמט כללי — משנים ל<b>מספר</b>', 'ערכים שונים ב־A, B או H בין השורות', 'לא הסתדר? הנציג שלכם בקלירשיפט יעזור'],
    'ואם משהו לא עובד, אלה השגיאות הנפוצות. הקובץ נשמר כאקסל רגיל ולא כ CSV. רווח או פסיק מיותר בתא, ואותם רואים כשפותחים את הקובץ בנוטפד, בלחיצה ימנית על הקובץ, ופתח באמצעות. תא הסכום בפורמט כללי, ומשנים אותו למספר. או ערכים שונים בעמודות A, B או H בין השורות. לא הסתדר? הנציג שלכם בקלירשיפט יעזור.'),
 dict(hero=end(['ממלאים שורה לכל תשלום: מזהה מוטב וסכום — והערה באנגלית, אם רוצים', 'A, B ו־H זהים בכל השורות — ושומרים כ־' + LTR('CSV'), LTR('New Order') + ' ← ' + LTR('CSV Payment Upload') + ' ← בחירת קובץ ← העלאה ← אישור בווטסאפ', 'מטבע התשלום נקבע לפי חשבון הבנק של המוטב']),
   say='לסיכום: ממלאים שורה לכל תשלום, עם מזהה המוטב והסכום, והערה באנגלית אם רוצים. עמודות A, B ו H זהות בכל השורות, ושומרים כ CSV. בפורטל: ניו אורדר, סי אס וי פיימנט אפלוד, בוחרים את הקובץ, לוחצים העלאה, ומאשרים את ההזמנה בווטסאפ, כמו כל הזמנה. ומטבע התשלום נקבע לפי חשבון הבנק של המוטב. יש שאלה? הנציג שלכם בקלירשיפט זמין לעזור.'),
]
# ---------------- English ----------------
E1, E2, E3 = 'Preparing the file', 'Uploading in the portal', 'If something goes wrong'
EMOCK = 'The Excel screens in this guide are illustrations with sample data — yours may look slightly different.'
EHEB = 'The portal screens here are shown in Hebrew. You can switch the portal to English at the top of the page.'
EDL = '<a href="csv-template.csv" download="csv-template.csv" style="color:#0a7c86;font-weight:700">download an empty template</a>'
STEPS_EN = [
 dict(hero=hero('Step-by-step guide · Payments', 'Uploading payments in a CSV file — many beneficiaries at once',
   'Instead of entering each payment separately, you fill in one file — one row per payment — and upload it to the portal. The beneficiaries must already be set up in your portal.',
   [E1, E2, E3]),
   say='In this guide we upload several payments at once, in a CSV file. Instead of entering each payment separately, you fill in one file, one row per payment, and upload it to the portal. The beneficiaries must already be set up in your portal.'),
 st('e_template', E1, 'Open the template in Excel',
    ['Your representative sends you the template — column <b>A</b> is already filled with your account ID', 'Row 1 is the header row — <b>don’t change it</b> and don’t move columns', 'No template? You can ' + EDL + ', and ask your representative for the account ID for column A'],
    'Open the template you received from your representative in Excel. Column A is already filled with your account ID. Row one is the header row. Don’t change it, and don’t move columns.', EMOCK),
 st('p_accounts', E1, 'Export your beneficiary list from the portal',
    ['In the portal: <b>Settings</b> › <b>Bank Accounts</b>', 'The <b>Bank Account ID</b> column (' + HE('מזהה חשבון בנק') + ') — this is the number that goes in the file', 'Click <b>Export to Excel</b> (' + HE('ייצוא לאקסל') + ') and copy the IDs from there'],
    'Now you need the ID of each beneficiary. In the portal, go to Settings, Bank Accounts. The Bank Account ID column holds the number that goes in the file. Click Export to Excel, and copy the IDs from there.',
    'Copy the ID exactly as it is, including leading zeros. ' + EHEB),
 st('e_filled', E1, 'One row per payment',
    ['<b>C</b> — the beneficiary’s bank account ID', '<b>D</b> — the amount, <b>number only</b>: no commas, no currency sign', '<b>F</b> — a note to the beneficiary, <b>optional</b>. If you write one — English letters and numbers only, for example INV 2008', 'Columns <b>E</b> and <b>G</b> stay empty'],
    'Fill in one row per payment. In column C, the beneficiary’s bank account ID. In column D, the amount, number only, with no commas and no currency sign. In column F you can write a note to the beneficiary, which is optional. If you write one, use English letters and numbers only, for example the invoice number. Columns E and G stay empty. And if the ID starts with zeros, set column C to Text before you paste, otherwise Excel removes them.',
    'Does the ID start with zeros? Set column C to <b>Text</b> before pasting — otherwise Excel removes them.'),
 st('p_cur', E1, 'The payment currency follows the beneficiary',
    ['The file has no column for the payment currency', 'Each beneficiary is paid <b>in the currency of their bank account</b> — as shown in the Currency column (' + HE('מטבע') + ') of the list', 'You can mix beneficiaries in different currencies in one file — the system splits them into separate orders'],
    'Note: the file has no column for the payment currency. Each beneficiary is paid in the currency of their bank account, as shown in the Currency column of the list. You can mix beneficiaries in different currencies in one file, and the system splits them into separate orders.',
    'Want to pay a beneficiary in another currency? They need a separate bank account in that currency.'),
 dict(st('p_fund', E1, 'Column A — where the funding comes from',
    ['Is the money <b>already in your balance</b> at Clearshift? Column A keeps the <b>account ID</b> from the template', 'Will the funding <b>come from your bank account</b>? In column A, write the <b>bank account ID</b> of the account you will transfer from', 'You find this ID on the same page — <b>Bank Accounts</b>, in the Bank Account ID column (' + HE('מזהה חשבון בנק') + ')'],
    'Column A sets where the funding comes from. If the money is already in your balance at Clearshift, column A keeps the account ID from the template. And if the funding will come later from your bank account, write in column A the ID of the bank account you will transfer the money from. You find this ID on the same page, Bank Accounts, in the Bank Account ID column.', 'One funding source for the whole file — either the balance, or one bank account.'), ak=12),
 st('e_same', E1, 'A, B and H — the same in every row',
    ['<b>A</b> — the funding ID, as in the previous step', '<b>B</b> — the currency you pay from: <b>USD</b> or <b>ILS</b>', '<b>H</b> — <b>Net</b>: the beneficiary receives the full amount, and the fee is on you. <b>Gross</b>: the fee is deducted from the amount', 'Copy all three to every row — exactly the same value'],
    'Three columns are the same in every row. A, the funding ID you chose. B, the currency you pay from, dollars or shekels. And H, Net or Gross. With Net, the beneficiary receives the full amount and the fee is on you. With Gross, the fee is deducted from the amount. Copy all three to every row, exactly the same value.'),
 st('e_saveas', E1, 'Save as CSV',
    ['<b>File</b> › <b>Save As</b>', 'File type: <b>CSV (Comma delimited)</b>', 'Click <b>Save</b>. If Excel asks about keeping the format — answer Yes'],
    'Save the file. File, Save As, and for the file type choose CSV, comma delimited. Click Save, and if Excel asks about keeping the format, answer Yes.',
    'Save a new CSV file each time — and keep the original template clean for next time.'),
 st('p_menu', E2, 'Open the upload screen',
    ['In the portal: <b>New Order</b>', 'Choose <b>CSV Payment Upload</b>'],
    'Now move to the portal. Click New Order, and choose CSV Payment Upload.'),
 st('p_file', E2, 'Choose the file',
    ['Click <b>Select files</b> (' + HE('בחירת קבצים') + ') and choose your CSV file', 'The file name appears below the button', 'Wrong file? Click <b>✖</b> and choose again'],
    'Click Select files, and choose the CSV file you saved. The file name appears below the button. Chose the wrong file? Click the X and choose again.'),
 st('p_go', E2, 'Upload',
    ['Before uploading — take a last look at the amounts and beneficiaries in the file', 'Click <b>Upload</b> (' + HE('העלאה') + ')', 'Wait for the message that the file was uploaded successfully — the orders are created, one order per currency'],
    'Before uploading, take a last look at the amounts and beneficiaries in the file. Click Upload, and wait for the message that the file was uploaded successfully. The orders are created, one order per currency.',
    'Got an error? The file was not accepted and no order was created — fix it and upload again.'),
 dict(copy=10, over={'kick': E2}),
 dict(copy=12, over={'kick': E2}),
 st('e_notepad', E3, 'Common errors',
    ['The file was saved as a regular Excel file, not as CSV', 'An extra space or comma in a cell — you can see it when you open the file in Notepad: right-click the file › Open with', 'The amount cell is in General format — change it to <b>Number</b>', 'Different values in A, B or H between rows', 'Still stuck? Your Clearshift representative will help'],
    'If something goes wrong, these are the common errors. The file was saved as a regular Excel file and not as CSV. An extra space or comma in a cell, which you can see when you open the file in Notepad, by right-clicking the file and choosing Open with. The amount cell is in General format, so change it to Number. Or different values in columns A, B or H between rows. Still stuck? Your Clearshift representative will help.'),
 dict(hero=end(['Fill in one row per payment: beneficiary ID and amount — and a note in English, if you want one', 'A, B and H are the same in every row — and save as CSV', 'New Order › CSV Payment Upload › choose the file › Upload › approve in WhatsApp', 'The payment currency follows the beneficiary’s bank account'], en=True),
   say='To sum up: fill in one row per payment, with the beneficiary ID and the amount, and a note in English if you want one. Columns A, B and H are the same in every row, and you save as CSV. In the portal: New Order, CSV Payment Upload, choose the file, click Upload, and approve the order in WhatsApp, like any other order. And the payment currency follows the beneficiary’s bank account. Any questions? Your Clearshift representative is happy to help.'),
]
RX = r'((?:const|let) STEPS=)(\[[\s\S]*?\])(;\n(?:const|let) HERO=)(\{[\s\S]*?\})(;\n)'
WIPS = lambda t: f'<div id="wip" style="position:fixed;top:0;left:0;right:0;z-index:60;background:#FFE8B3;color:#6b4a00;font:600 12.5px/1.2 system-ui,Arial;text-align:center;padding:5px 8px">{t}</div><style>body{{padding-top:26px!important}}</style>'
LANGCSS = '<style>#lang a[data-l="ar"],#lang a[data-l="fr"],#lang .lgt span[lang="ar"],#lang .lgt span[lang="fr"]{display:none!important}</style>'
def build(NAME, TITLE, STEPS, shellname, lang):
    shell = open(L + shellname, encoding='utf-8').read(); m = re.search(RX, shell)
    aj = L + NAME + '.a.json'; have = set(json.load(open(aj))) if os.path.exists(aj) else set()
    steps, H, rec = [], {}, []
    pos = 0; SH = json.loads(m.group(2))
    for s in STEPS:
        if 'copy' in s:
            o = dict(SH[s['copy']]); o.update(s.get('over', {})); steps.append(o); continue
        i = s.get('ak', pos); pos += 0 if 'ak' in s else 1
        o = {'ak': f'{NAME}:{i}'}
        if 'hero' in s: o['kind'] = 'hero'; H[str(len(steps))] = s['hero']
        else: o.update(kind='step', img=img(s['img']), kick=s['kick'], title=s['title'], rows=s['rows'], tip=s['tip'])
        steps.append(o); rec.append([f'cs-{lang}-csv-upload-{i}', s['say']])
    full = all(o['ak'] in have for o in steps if o['ak'].startswith(NAME + ':'))
    t = shell[:m.start()] + m.group(1) + json.dumps(steps, ensure_ascii=False) + m.group(3) + json.dumps(H, ensure_ascii=False) + m.group(5) + shell[m.end():]
    if lang == 'he': t, n = re.subn(r'const F=\{[^}]*\};?', 'const F={"en": "csv-upload-en.html"};', t, count=1); assert n
    t = re.sub(r'<script src="pip\.js[^"]*"></script>', '', t)
    t = re.sub(r'<title>[^<]*</title>', '<title>' + ('קלירשיפט: ' if lang == 'he' else 'Clearshift guide: ') + TITLE + '</title>', t, count=1)
    wip = '' if full else WIPS('בבנייה · עדיין בלי קול' if lang == 'he' else 'In progress · no narration yet')
    t = re.sub(r'(<body[^>]*>)', lambda mm: mm.group(1) + wip + (LANGCSS if lang == 'he' else ''), t, count=1)
    open(L + NAME + '.html', 'w', encoding='utf-8').write(t)
    json.dump(rec, open(f'{D}/rec_{lang}_csv.json', 'w'), ensure_ascii=False)
    print(NAME, len(steps), 'steps', len(t) // 1024, 'KB', 'FULL' if full else 'wip')
if __name__ == '__main__':
    build('csv-upload', 'העלאת תשלומים בקובץ CSV', STEPS_HE, 'world.html', 'he')
    build('csv-upload-en', 'Uploading payments in a CSV file', STEPS_EN, 'world-en.html', 'en')
