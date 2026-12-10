# Renders illustrative client-view screens (Sumsub WebSDK / Zoho Sign) with fake data only.
import json, os, asyncio
from playwright.async_api import async_playwright
D = '/home/claude/docs'
FONT = ''.join(
    f"@font-face{{font-family:H;font-weight:{w};src:url(file://{D}/fonts/heebo-{s}-{w}-normal.woff2)}}"
    for s in ('hebrew', 'latin') for w in (400, 500, 700))
CSS = FONT + """
*{box-sizing:border-box}body{margin:0;font-family:H,sans-serif;background:#eef1f6;color:#1c2333}
.ph{width:390px;margin:0 auto;background:#fff;min-height:100px;padding:18px 20px 22px}
.top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.brand{font-weight:700;font-size:17px;color:#167398}.step{font-size:12px;color:#7a8399}
.bar{height:4px;background:#e6e9f0;border-radius:3px;margin-bottom:18px}.bar i{display:block;height:100%;background:#2f6bff;border-radius:3px}
h2{font-size:21px;margin:0 0 6px}p.s{margin:0 0 16px;color:#5b6478;font-size:14px;line-height:1.45}
.f{margin-bottom:12px}.f label{display:block;font-size:13px;color:#5b6478;margin-bottom:5px}
.in{border:1px solid #d5dae4;border-radius:10px;padding:10px 12px;font-size:15px;min-height:42px;background:#fff}
.in.e{color:#a0a7b6}.in.sel:after{content:'⌄';float:left;color:#7a8399}
.row2{display:flex;gap:10px}.row2 .f{flex:1}
.rad{display:flex;gap:8px;flex-wrap:wrap}.rad span{border:1px solid #d5dae4;border-radius:20px;padding:7px 14px;font-size:14px}
.rad span.on{border-color:#2f6bff;background:#eef3ff;color:#2f6bff;font-weight:500}
.up{border:1.5px dashed #b9c3d6;border-radius:12px;padding:14px;text-align:center;color:#5b6478;font-size:14px;background:#fafbfd}
.up b{display:block;color:#2f6bff;font-size:14px;margin-top:3px}.up.ok{border-style:solid;border-color:#3cb371;background:#f1fbf5;color:#256b45}
.btn{display:block;text-align:center;background:#2f6bff;color:#fff;border-radius:12px;padding:13px;font-weight:700;font-size:16px;margin-top:16px}
.btn.g{background:#fff;color:#2f6bff;border:1px solid #2f6bff}
.chk{display:flex;gap:10px;align-items:flex-start;font-size:14px;line-height:1.45;margin:10px 0}
.chk i{flex:0 0 20px;height:20px;border:2px solid #9aa4b8;border-radius:5px;margin-top:1px}.chk i.on{background:#2f6bff;border-color:#2f6bff;position:relative}
.chk i.on:after{content:'✓';color:#fff;position:absolute;top:-3px;right:3px;font-size:14px}
.card{border:1px solid #e1e5ee;border-radius:12px;padding:12px 14px;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;font-size:14px}
.card small{display:block;color:#7a8399;font-size:12px}.tag{font-size:12px;border-radius:12px;padding:3px 9px;background:#eef3ff;color:#2f6bff}
.tag.ok{background:#e8f7ee;color:#2b8a52}.tag.w{background:#fff4e0;color:#a86a00}
.sec{font-weight:700;font-size:15px;margin:14px 0 8px;color:#1c2333}
.ok{color:#2b8a52}.big{font-size:64px;text-align:center;margin:20px 0 6px}
.oval{width:220px;height:280px;border-radius:50%;border:4px solid #2f6bff;margin:10px auto 14px;background:radial-gradient(#dfe7f7,#c9d3e6);display:flex;align-items:center;justify-content:center;font-size:80px;color:#9fb0cc}
.idc{display:flex;gap:10px}.idc .up{flex:1;padding:22px 8px}
.ltr{direction:ltr;text-align:left}
/* Zoho Sign look */
.z{direction:ltr;text-align:left;width:560px;background:#fff;margin:0 auto}
.zbar{background:#226db4;color:#fff;padding:10px 16px;display:flex;justify-content:space-between;align-items:center;font-size:14px}
.zbar b{font-size:16px}.zbtn{background:#ffb400;color:#1c2333;border-radius:6px;padding:7px 16px;font-weight:700;font-size:14px}
.zbtn.b{background:#226db4;color:#fff}.zbtn.w{background:#fff;color:#226db4}
.doc{margin:16px;border:1px solid #d8dce4;padding:22px 26px;font-family:H,sans-serif;direction:rtl;text-align:right;font-size:13px;line-height:1.7;color:#333;background:#fff;box-shadow:0 2px 6px #0001}
.doc h3{margin:0 0 8px;font-size:16px}.ln{height:8px;background:#e9ecf2;border-radius:4px;margin:7px 0}
.sig{display:inline-block;border:2px dashed #ffb400;background:#fff8e1;border-radius:6px;padding:8px 14px;color:#8a5a00;font-weight:700;direction:ltr}
.sig.done{border:none;background:none;color:#1a3d8f;font-family:'FreeSerif',serif;font-style:italic;font-size:24px;padding:2px 10px}
.zmail{width:560px;margin:0 auto;background:#fff;direction:ltr;text-align:left;font-size:14px}
.zmail .hd{padding:14px 18px;border-bottom:1px solid #eee}.zmail .bd{padding:24px 30px;text-align:center;background:#f6f8fb}
.dlg{width:470px;margin:0 auto;background:#fff;direction:ltr;text-align:left;border-radius:10px;box-shadow:0 6px 24px #0003;padding:18px 20px}
.tabs{display:flex;gap:18px;border-bottom:1px solid #e3e6ec;margin:10px 0 14px;font-size:14px}.tabs span{padding-bottom:8px}.tabs .on{border-bottom:3px solid #226db4;color:#226db4;font-weight:700}
.pad{height:120px;border:1px solid #dfe3ea;border-radius:8px;display:flex;align-items:center;justify-content:center;font-family:'FreeSerif',serif;font-style:italic;font-size:34px;color:#1a3d8f}
"""
def ss(title, step, pct, body):  # Sumsub WebSDK-like phone screen (Hebrew)
    return f'<div class="ph" dir="rtl"><div class="top"><span class="brand">ClearShift</span><span class="step">{step}</span></div><div class="bar"><i style="width:{pct}%"></i></div><h2>{title}</h2>{body}</div>'
def f(lbl, val, hl=False, empty=False, sel=False):
    return f'<div class="f"{" data-hl" if hl else ""}><label>{lbl}</label><div class="in{" e" if empty else ""}{" sel" if sel else ""}">{val}</div></div>'
def rad(lbl, opts, on, hl=False):
    return f'<div class="f"{" data-hl" if hl else ""}><label>{lbl}</label><div class="rad">' + ''.join(f'<span class="{"on" if o==on else ""}">{o}</span>' for o in opts) + '</div></div>'
def chk(t, on=False, hl=False):
    return f'<div class="chk"{" data-hl" if hl else ""}><i class="{"on" if on else ""}"></i><span>{t}</span></div>'
BTN = lambda t='המשך', hl=True: f'<div class="btn"{" data-hl" if hl else ""}>{t}</div>'
UP = lambda t, ok=False, hl=False, sub='העלאת קובץ': f'<div class="up{" ok" if ok else ""}"{" data-hl" if hl else ""}>{"✓ " if ok else "📎 "}{t}<b>{"הועלה" if ok else sub}</b></div>'

S = {}
# ---------- Sumsub, private / sole proprietor (individual) ----------
S['s_link'] = '<div class="ph" dir="rtl" style="background:#efeae2"><div style="background:#fff;border-radius:12px;padding:12px 14px;font-size:14px;line-height:1.5;max-width:300px;margin-right:auto;box-shadow:0 1px 2px #0002">היי, מצורף הקישור להשלמת הרישום בקלירשיפט 🙏<div data-hl style="color:#1a73e8;margin-top:6px;direction:ltr;text-align:left">https://in.sumsub.com/websdk/p/…</div><div style="color:#8a8f98;font-size:11px;text-align:left;margin-top:4px">10:24</div></div></div>'
S['s_consent'] = ss('הסכמה לעיבוד נתונים', 'שלב 1', 6, '<p class="s">כדי לפתוח את החשבון בקלירשיפט נבקש מכם מספר פרטים ומסמכים, וזיהוי קצר עם המצלמה. המידע מאובטח ומשמש רק לפתיחת החשבון.</p>' + chk('קראתי ואני מסכים/ה לתנאי השימוש ולמדיניות הפרטיות', True, True) + BTN('הסכמה והמשך'))
S['s_pers'] = ss('פרטים אישיים', 'שאלון · 1', 18, '<div class="row2">' + f('שם פרטי באנגלית', 'ISRAEL', True) + f('שם משפחה באנגלית', 'ISRAELI', True) + '</div>' + rad('אזרח/ית ישראל?', ['כן', 'לא'], 'כן') + f('מספר תעודת זהות', '0 0 0 0 0 0 0 0 0', True) + f('ארץ לידה', 'ישראל', sel=True) + '<div class="sec">כתובת מגורים</div><div class="row2">' + f('רחוב', 'הרצל') + f('מספר', '1') + '</div><div class="row2">' + f('עיר', 'תל אביב') + f('מיקוד', '6100000') + '</div>' + BTN(hl=False))
S['s_job'] = ss('מצב משפחתי ותעסוקה', 'שאלון · 2', 30, rad('מצב משפחתי', ['רווק/ה', 'נשוי/אה', 'אחר'], 'נשוי/אה') + rad('בן/בת הזוג שותף/ה בחשבון?', ['כן', 'לא'], 'לא') + rad('סטטוס תעסוקה', ['שכיר/ה', 'עצמאי/ת', 'פנסיונר/ית'], 'שכיר/ה', True) + f('שם המעסיק', 'Example Ltd', True) + '<div class="row2">' + f('תפקיד', 'מנהל/ת') + f('שנות ניסיון', '10') + '</div>' + f('תחום', 'שירותים') + f('LinkedIn (אם אין — None)', 'None', empty=True) + BTN(hl=False))
S['s_funds'] = ss('מקור הכספים', 'שאלון · 3', 42, f('מאיפה מגיע הכסף להעברות? (אפשר כמה)', '<span class="tag">משכורת</span> <span class="tag">חסכונות</span>', True, sel=True) + f('תיאור קצר', 'חסכונות ממשכורת לאורך השנים') + '<div class="f" data-hl><label>מסמך תומך (חובה)</label>' + UP('תלוש שכר / דף חשבון בנק') + '</div>' + BTN(hl=False))
S['s_purpose'] = ss('מטרת ההעברות והיקף', 'שאלון · 4', 54, f('מטרת ההעברות', 'העברה לבן משפחה בחו"ל', True, sel=True) + f('פירוט', 'תמיכה חודשית בבן משפחה הגר בחו"ל') + rad('ההעברות יהיו', ['שוטפות', 'חד-פעמיות'], 'שוטפות') + '<div class="row2">' + f('מספר העברות בשנה', '6–12', sel=True) + f('סכום שנתי משוער ($)', '50,000') + '</div>' + rad('לאן הכסף עובר?', ['לחשבון שלי', 'לחשבון של צד ג\''], 'לחשבון של צד ג\'', True) + BTN(hl=False))
S['s_decl'] = ss('הצהרות', 'שאלון · 5', 64, rad('האם את/ה איש ציבור (PEP) או קרוב של איש ציבור?', ['כן', 'לא'], 'לא', True) + rad('האם סורבת בעבר לשירות בנקאי?', ['כן', 'לא'], 'לא') + rad('האם את/ה אזרח/ית או תושב/ת ארה"ב?', ['כן', 'לא'], 'לא', True) + rad('האם יש לך תושבות מס במדינה נוספת?', ['כן', 'לא'], 'לא') + BTN(hl=False))
S['s_bank'] = ss('חשבון הבנק שלך בישראל', 'שאלון · 6', 74, f('שם בעל/ת החשבון', 'ISRAEL ISRAELI') + f('בנק', 'בנק לדוגמה', sel=True) + '<div class="row2">' + f('סניף', '123', True) + f('מספר חשבון', '••••••', True) + '</div><div class="f" data-hl><label>אישור ניהול חשבון או צילום צ\'ק (חובה)</label>' + UP('אישור ניהול חשבון') + '</div>' + BTN(hl=False))
S['s_third'] = ss('חשבון היעד (צד ג\')', 'שאלון · 7', 82, f('מדינת החשבון', 'ארצות הברית', sel=True) + f('שם בעל/ת החשבון', 'JOHN EXAMPLE', True) + '<div class="row2">' + f('מטבע', 'USD', sel=True) + f('SWIFT', 'EXAMPLEXX') + '</div>' + f('שם הבנק (אותיות ורווחים בלבד)', 'Example Bank', True) + '<div class="f" data-hl><label>מכתב מהבנק של חשבון היעד + תעודה מזהה של בעל/ת החשבון</label>' + UP('מכתב בנק') + '</div>' + BTN(hl=False))
S['s_qsend'] = ss('סיום השאלון', 'שאלון · 8', 88, '<p class="s">עברו על הפרטים — אפשר לחזור אחורה ולתקן.</p>' + chk('אני מצהיר/ה שכל הפרטים שמסרתי נכונים ומלאים', True, True) + chk('אני מאשר/ת להתחיל בתהליך הזיהוי', True, True) + BTN('המשך'))
S['s_idtype'] = ss('מסמך מזהה', 'זיהוי · 1', 92, f('מדינה שהנפיקה את המסמך', 'ישראל', True, sel=True) + '<div class="sec">בחרו סוג מסמך</div><div class="card" data-hl><span>🪪 תעודת זהות</span><span class="tag">שני צדדים</span></div><div class="card"><span>🚗 רישיון נהיגה</span><span class="tag">שני צדדים</span></div><div class="card"><span>📘 דרכון</span><span class="tag">עמוד התמונה</span></div>')
S['s_idup'] = ss('צלמו את התעודה', 'זיהוי · 2', 95, '<p class="s">צילום מקורי בצבע, כל 4 הפינות בתוך התמונה, בלי סנוור. לא צילום מסך.</p><div class="idc" data-hl>' + UP('צד קדמי', sub='צילום / העלאה') + UP('צד אחורי', sub='צילום / העלאה') + '</div>' + BTN())
S['s_selfie'] = ss('זיהוי פנים', 'זיהוי · 3', 98, '<div class="oval" data-hl>🙂</div><p class="s" style="text-align:center">מקמו את הפנים בתוך המסגרת, במקום מואר ובלי משקפי שמש — ועקבו אחרי ההוראות על המסך.</p>' + BTN('התחלה'))
S['s_done'] = ss('השלמת בהצלחה', 'סיום', 100, '<div class="big ok" data-hl>✓</div><p class="s" style="text-align:center">הפרטים והמסמכים נשלחו לבדיקה. נעדכן אתכם ברגע שהחשבון יאושר.</p>')
# ---------- Sumsub, company (Ltd) after hand-over ----------
S['c_info'] = ss('מידע על החברה', 'שלב 1 מתוך 4', 25, '<p class="s">מילאנו עבורכם את הפרטים מנסח החברה — בדקו שהכול נכון.</p>' + f('שם החברה', 'דוגמה בע"מ', True) + '<div class="row2">' + f('מספר חברה', '51-000000-0') + f('תאריך רישום', '01.01.2020') + '</div>' + f('כתובת רשומה', 'הרצל 1, תל אביב') + BTN())
S['c_docs'] = ss('מסמכי חברה', 'שלב 2 מתוך 4', 45, UP('נסח חברה', True, True) + '<div style="height:10px"></div>' + UP('מסמך נוסף (אם התבקש)', sub='העלאה') + BTN())
S['c_parties'] = ss('צדדים קשורים', 'שלב 3 מתוך 4', 60, '<p class="s">האנשים הקשורים לחברה — נציג, בעלי מניות ודירקטורים.</p><div class="card" data-hl><span>ישראל ישראלי<small>נציג · בעל מניות 100%</small></span><span class="tag ok">מולא</span></div><div class="card"><span>דנה ישראלי<small>דירקטורית</small></span><span class="tag ok">מולא</span></div>' + BTN())
S['c_kyc1'] = ss('טופס הכרת לקוח — עמוד 1', 'שלב 4 מתוך 4', 70, '<p class="s">רוב השדות כבר מולאו. בדקו, והשלימו רק שדה ריק.</p>' + f('תחום פעילות', 'יבוא ושיווק') + '<div class="row2">' + f('מספר עובדים', '1–10') + f('מחזור שנתי משוער ($)', '500,000') + '</div>' + f('אתר אינטרנט', 'www.example.co.il', True) + BTN())
S['c_kyc2'] = ss('טופס הכרת לקוח — עמוד 2', 'שלב 4 מתוך 4', 80, '<div class="sec">חשבון הבנק של החברה</div>' + f('בעל החשבון', 'דוגמה בע"מ') + f('בנק', 'בנק לדוגמה', sel=True) + '<div class="row2">' + f('סניף', 'יש להשלים', True, True) + f('מספר חשבון', 'יש להשלים', True, True) + '</div>' + UP('אישור ניהול חשבון', True) + BTN())
S['c_kyc3'] = ss('טופס הכרת לקוח — עמוד 3', 'שלב 4 מתוך 4', 90, '<p class="s">שתי הצהרות לפני השליחה — רק אתם יכולים לאשר אותן.</p>' + chk('אני מצהיר/ה שהפרטים שמסרתי נכונים, מלאים ומעודכנים', False, True) + chk('אני מתחייב/ת לעדכן את קלירשיפט על כל שינוי בפרטים', False, True) + BTN())
S['c_check'] = ss('אנו בודקים את הנתונים שלך', 'זיהוי', 94, '<p class="s">נשאר רק זיהוי אישי של כל אחד מהאנשים ברשימה.</p><div class="card"><span>ישראל ישראלי<small>נציג</small></span><span class="btn" data-hl style="margin:0;padding:7px 12px;font-size:13px">התחלת זיהוי</span></div><div class="card"><span>דנה ישראלי<small>דירקטורית</small></span><span><span class="tag" data-hl>העתק קישור</span> <span class="tag">שלח לאימייל</span></span></div>')
S['c_id2'] = ss('מסמך מזהה נוסף', 'זיהוי · 3', 96, '<p class="s">לנציג החברה נדרשות שתי תעודות שונות בתוקף.</p><div class="card"><span>🪪 תעודת זהות</span><span class="tag ok">✓ הועלה</span></div><div class="card" data-hl><span>🚗 רישיון נהיגה או 📘 דרכון</span><span class="tag w">להעלות</span></div>' + BTN())
# ---------- Sole proprietor review ----------
S['o_review'] = ss('השאלון — מולא מראש', 'שאלון', 40, '<p class="s">מילאנו עבורכם את מה שידוע לנו. עברו על כל חלק, תקנו אם צריך והשלימו שדות ריקים.</p><div class="card"><span>פרטים אישיים</span><span class="tag ok">✓</span></div><div class="card"><span>העסק — שם, תחום ומחזור</span><span class="tag ok">✓</span></div><div class="card" data-hl><span>מספר תעודת זהות</span><span class="tag w">להשלים</span></div><div class="card" data-hl><span>חשבון הבנק — מספר חשבון</span><span class="tag w">להשלים</span></div><div class="card"><span>מקור הכספים ומטרת ההעברות</span><span class="tag ok">✓</span></div>' + BTN())
S['o_biz'] = ss('פרטי העסק', 'שאלון · 2', 50, f('שם העסק (אם יש)', 'ישראלי שיווק', True) + f('מספר עוסק מורשה', '000000000') + f('תחום הפעילות', 'יבוא ושיווק') + '<div class="row2">' + f('מחזור שנתי משוער ($)', '200,000') + f('אתר אינטרנט', 'אין', empty=True) + '</div><div class="f" data-hl><label>אין אתר? תמונות של המוצרים או העסק</label>' + UP('תיעוד פעילות העסק') + '</div>' + BTN(hl=False))
# ---------- Zoho Sign ----------
S['z_mail'] = '<div class="zmail"><div class="hd"><b>Zoho Sign</b> &lt;noreply@zohosign.com&gt;<br><span style="color:#555">Sapir Kuznitsky has requested you to sign "מסמכי פתיחת חשבון — קלירשיפט"</span></div><div class="bd"><div style="font-size:16px;margin-bottom:14px">Sapir Kuznitsky (ClearShift) has requested you to review and sign</div><span class="zbtn b" data-hl style="font-size:16px;padding:11px 26px">Start Signing</span><div style="color:#777;font-size:12px;margin-top:16px">Powered by Zoho Sign</div></div></div>'
S['z_otp'] = '<div class="dlg"><b style="font-size:17px">Verify your identity</b><p style="color:#555;font-size:14px">A verification code has been sent to <b>+972 5X-XXX-1234</b></p><div class="in" data-hl style="letter-spacing:8px;font-size:20px;direction:ltr">● ● ● ● ● ●</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:14px"><span style="color:#226db4;font-size:13px">Resend code</span><span class="zbtn b" data-hl>Verify</span></div></div>'
def zdoc(title, sigs, start=False, finish=False, note='', stamp=''):
    btn = '<span class="zbtn" data-hl>Start</span>' if start else ('<span class="zbtn" data-hl>Finish</span>' if finish else '<span class="zbtn w">Next ›</span>')
    return f'<div class="z"><div class="zbar"><b>{title}</b>{btn}</div><div class="doc"><h3>{title}</h3>' + '<div class="ln"></div>' * 6 + f'{note}<div style="margin-top:16px;display:flex;gap:18px;align-items:center;justify-content:flex-start">{sigs}</div>{stamp}</div></div>'
SIG = lambda hl=True: f'<span class="sig"{" data-hl" if hl else ""}>✍ Signature</span>'
SDONE = '<span class="sig done">Israel Israeli</span>'
DATE = lambda hl=False: f'<span class="sig"{" data-hl" if hl else ""} style="border-color:#9ab;background:#f3f6fa;color:#456">📅 10/12/2026</span>'
S['z_start'] = zdoc('מסמכי פתיחת חשבון', SIG(False) + DATE(), start=True)
S['z_field'] = zdoc('הצהרת נהנים', SIG() + DATE())
S['z_dialog'] = '<div class="dlg"><b style="font-size:17px">Signature</b><div class="tabs"><span>Draw</span><span class="on">Type</span><span>Upload</span></div><div class="in" style="direction:ltr;margin-bottom:10px">Israel Israeli</div><div class="pad">Israel Israeli</div><div style="display:flex;justify-content:flex-end;margin-top:14px"><span class="zbtn b" data-hl>Sign</span></div></div>'
S['z_next'] = zdoc('תנאי החשבון', SDONE + DATE(), note='<div style="color:#226db4;font-size:12px;direction:ltr;text-align:left">2 of 5 fields completed</div>')
S['z_finish'] = zdoc('מסמכי פתיחת חשבון', SDONE + DATE(), finish=True, note='<div style="color:#2b8a52;font-size:12px;direction:ltr;text-align:left">All fields completed</div>')
S['z_done'] = '<div class="z" style="padding:34px;text-align:center"><div class="big ok" data-hl style="margin-top:0">✓</div><b style="font-size:19px">You have successfully signed the document</b><p style="color:#555;font-size:14px">A copy of the signed document will be emailed to you once all parties have signed.</p></div>'
S['z_org'] = zdoc('החלטת ארגון', SIG(), start=True, note='<p style="margin:10px 0 0">הוחלט לפתוח חשבון בקלירשיפט ולמנות את מורשי החתימה…</p>')
S['z_voucher'] = zdoc('שובר', SIG() + DATE(True))

async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 600, 'height': 900}, device_scale_factor=2)
        for k, body in S.items():
            await pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="w" style="display:inline-block;width:100%;padding:14px 0">{body}</div></body></html>')
            await pg.evaluate('document.fonts.ready')
            el = await pg.query_selector('#w > div')
            bb = await el.bounding_box()
            await el.screenshot(path=f'{D}/src/{k}.jpg', type='jpeg', quality=92)
            boxes = await pg.evaluate('''()=>{const r=document.querySelector('#w > div').getBoundingClientRect();return [...document.querySelectorAll('[data-hl]')].map(e=>{const b=e.getBoundingClientRect();return [b.left-r.left,b.top-r.top,b.right-r.left,b.bottom-r.top].map(v=>Math.round(v*2))})}''')
            out[k] = {'w': round(bb['width'] * 2), 'h': round(bb['height'] * 2), 'hl': boxes}
        await b.close()
    json.dump(out, open(f'{D}/src/boxes.json', 'w'), indent=0)
    print(len(out), 'screens')
asyncio.run(main())
