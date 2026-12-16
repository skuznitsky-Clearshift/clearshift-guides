# Illustrative non-portal screens (Excel, Save As, Notepad) with sample data only.
import json, asyncio, sys
EN = len(sys.argv) > 1 and sys.argv[1] == 'en'
PX = 'e_' if EN else 'x_'
from playwright.async_api import async_playwright
D = '/home/claude/csv'
FONT = ''.join(f"@font-face{{font-family:H;font-weight:{w};src:url(file://{D}/fonts/heebo-{s}-{w}-normal.woff2)}}" for s in ('hebrew', 'latin') for w in (400, 500, 700))
CSS = FONT + """
*{box-sizing:border-box}body{margin:0;background:#e9edf2;font-family:H,'DejaVu Sans',sans-serif}
.xl{width:1180px;background:#fff;border:1px solid #c8ccd2;direction:ltr;font-size:13px}
.rib{background:#217346;color:#fff;padding:7px 12px;display:flex;justify-content:space-between;font-size:13px}
.fx{display:flex;border-bottom:1px solid #d4d4d4;font-size:13px}.fx b{width:70px;padding:5px 8px;border-right:1px solid #d4d4d4;color:#555;font-weight:400}.fx span{padding:5px 10px;color:#333}
table{border-collapse:collapse;width:100%;table-layout:fixed}td,th{border:1px solid #d9d9d9;padding:6px 7px;height:30px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
th{background:#f3f3f3;color:#555;font-weight:400;font-size:12px;text-align:center}
td.rn{background:#f3f3f3;color:#555;text-align:center;width:38px}
td.h{font-weight:700;background:#fff;white-space:normal;height:48px;line-height:1.25;font-size:12.5px;vertical-align:middle}td.t{text-align:left}td.g{background:#f6f6f6;color:#aaa}td.n{text-align:right}
.dlg{width:760px;background:#fff;border:1px solid #9aa4b0;box-shadow:0 10px 30px #0003;direction:rtl;font-size:14px}
.dlg .t{background:#f3f3f3;padding:9px 14px;border-bottom:1px solid #ddd;font-weight:500}
.dlg .b{padding:16px 18px}.row{display:flex;align-items:center;gap:12px;margin:10px 0}.row label{width:110px;color:#333}
.in{flex:1;border:1px solid #8a8f98;padding:6px 9px;background:#fff;min-height:32px}.in.sel:after{content:'⌄';float:left;color:#666}
.list{border:1px solid #8a8f98;margin-top:-6px;margin-right:122px;background:#fff}.list div{padding:5px 9px}.list .on{background:#cce4f7}
.btns{display:flex;gap:10px;justify-content:flex-start;margin-top:16px}.btns span{border:1px solid #8a8f98;padding:5px 22px;background:#f0f0f0}.btns .p{background:#0067c0;color:#fff;border-color:#0067c0}
.np{width:980px;background:#fff;border:1px solid #c8ccd2;direction:ltr}
.np .t{background:#f3f3f3;padding:8px 12px;font-size:13px;border-bottom:1px solid #ddd}.np .m{padding:4px 12px;font-size:13px;color:#333;border-bottom:1px solid #eee}
.np pre{margin:0;padding:14px 16px;font:15px/1.75 'DejaVu Sans Mono',monospace;color:#222}
.bad{background:#ffd8a8;outline:2px solid #ff9f1c;border-radius:3px}
"""
HDR = ['Funding Bank Account Ref #', 'Funding Currency', 'Bank Account Ref #', 'Amount', 'Client ID (Optional)', 'Note To Beneficiary', 'Transaction # (Optional)', 'Net/Gross']
ACC = 'ACC-12345'
def xl(rows, hl_cols=(), hl_rows=(), name=('Payments template.xlsx' if EN else 'תבנית תשלומים.xlsx'), cell='A1', cellv='Funding Bank Account Ref #'):
    cols = 'ABCDEFGH'; w = [190, 120, 170, 90, 130, 170, 160, 90]
    h = f'<div class="xl"><div class="rib"><span>Excel</span><span>{name}</span><span></span></div><div class="fx"><b>{cell}</b><span>{cellv}</span></div><table><colgroup><col style="width:38px">' + ''.join(f'<col style="width:{x}px">' for x in w) + '</colgroup>'
    h += '<tr><th></th>' + ''.join(f'<th{" data-hl" if c in hl_cols else ""}>{c}</th>' for c in cols) + '</tr>'
    h += '<tr><td class="rn">1</td>' + ''.join(f'<td class="h">{x}</td>' for x in HDR) + '</tr>'
    for i, r in enumerate(rows):
        h += f'<tr{" data-hl" if i in hl_rows else ""}><td class="rn">{i+2}</td>' + ''.join(f'<td class="{"g" if j in (4,6) else ("n" if j==3 else "")}">{v}</td>' for j, v in enumerate(r)) + '</tr>'
    for k in range(len(rows) + 2, 9): h += f'<tr><td class="rn">{k}</td>' + '<td></td>' * 8 + '</tr>'
    return h + '</table></div>'
R1 = [ACC, 'USD', '00096', '5000', '', 'INV 2008', '', 'Net']
R2 = [ACC, 'USD', '00095', '3200', '', 'INV 2009', '', 'Net']
R3 = [ACC, 'USD', '00072', '1750', '', 'INV 2010', '', 'Net']
R4 = [ACC, 'USD', '00076', '9400', '', 'INV 2011', '', 'Net']
S = {}
S['x_template'] = xl([[ACC, '', '', '', '', '', '', '']], hl_cols=('A',), cell='A2', cellv=ACC)
S['x_filled'] = xl([R1, R2, R3, R4], hl_cols=('C', 'D', 'F'), cell='D5', cellv='9400')
S['x_same'] = xl([R1, R2, R3, R4], hl_cols=('A', 'B', 'H'), cell='A5', cellv=ACC)
if EN:
    S['x_saveas'] = ('<div class="dlg" style="direction:ltr"><div class="t">Save As</div><div class="b"><div class="row"><label>File name:</label><div class="in">Payments December</div></div>'
    '<div class="row" data-hl><label>Save as type:</label><div class="in">CSV (Comma delimited) (*.csv)</div></div>'
    '<div class="list" style="margin-right:0;margin-left:122px"><div>Excel Workbook (*.xlsx)</div><div class="on">CSV (Comma delimited) (*.csv)</div><div>PDF (*.pdf)</div></div>'
    '<div class="btns" style="justify-content:flex-end"><span class="p" data-hl>Save</span><span>Cancel</span></div></div></div>')
else:
    S['x_saveas'] = ('<div class="dlg"><div class="t">שמירה בשם</div><div class="b"><div class="row"><label>שם הקובץ:</label><div class="in">תשלומים דצמבר</div></div>'
        '<div class="row" data-hl><label>שמור כסוג:</label><div class="in sel">CSV (מופרד באמצעות פסיקים) (*.csv)</div></div>'
        '<div class="list"><div>חוברת עבודה של Excel (*.xlsx)</div><div class="on">CSV (מופרד באמצעות פסיקים) (*.csv)</div><div>PDF (*.pdf)</div></div>'
        '<div class="btns"><span class="p" data-hl>שמור</span><span>ביטול</span></div></div></div>')
lines = ','.join(HDR) + '\n' + ','.join(R1) + '\n' + ','.join(R2) + '\n' + ','.join(R3[:3]) + ',<span class="bad" data-hl>1750 </span>,,INV 2010,,Net\n' + ','.join(R4)
S['x_notepad'] = f'<div class="np"><div class="t">{'Payments December' if EN else 'תשלומים דצמבר'}.csv - Notepad</div><div class="m">File &nbsp; Edit &nbsp; View</div><pre>{lines}</pre></div>'
S['x_ok'] = '<div style="width:640px;background:#fff;border:1px solid #d9dee6;border-radius:10px;padding:18px 22px;direction:rtl;font-size:15px"><div data-hl style="display:flex;gap:10px;align-items:center;background:#e8f7ee;border:1px solid #9bd3b0;color:#1f7a45;border-radius:8px;padding:12px 14px;font-weight:500">✓ הקובץ הועלה בהצלחה</div></div>'

async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1300, 'height': 900}, device_scale_factor=1.5)
        for k, body in S.items():
            await pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="w" style="display:inline-block;padding:18px">{body}</div></body></html>')
            await pg.evaluate('document.fonts.ready')
            el = await pg.query_selector('#w > div'); bb = await el.bounding_box()
            await el.screenshot(path=f'{D}/src/{PX}{k[2:]}.jpg', type='jpeg', quality=92)
            boxes = await pg.evaluate('''()=>{const r=document.querySelector('#w > div').getBoundingClientRect();const cols={};
              const out=[...document.querySelectorAll('[data-hl]')].filter(e=>e.tagName!=='TH').map(e=>{const b=e.getBoundingClientRect();return [b.left-r.left,b.top-r.top,b.right-r.left,b.bottom-r.top]});
              document.querySelectorAll('th[data-hl]').forEach(th=>{const b=th.getBoundingClientRect();const t=th.closest('table').getBoundingClientRect();out.push([b.left-r.left,b.top-r.top,b.right-r.left,t.bottom-r.top])});
              return out.map(a=>a.map(v=>Math.round(v*1.5)))}''')
            out[PX + k[2:]] = {'w': round(bb['width'] * 1.5), 'h': round(bb['height'] * 1.5), 'hl': boxes}
        await b.close()
    import os
    bf = f'{D}/src/boxes.json'; allb = json.load(open(bf)) if os.path.exists(bf) else {}
    allb.update(out); json.dump(allb, open(bf, 'w'))
    print(len(out))
asyncio.run(main())
