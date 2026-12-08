import re,json
L='/home/claude/live/'
RX=r'((?:const|let) STEPS=)(\[[\s\S]*?\])(;\n(?:const|let) HERO=)(\{[\s\S]*?\})(;\n)'
PORTAL='https://www1.clearshiftinc.com/portal'
he=lambda t:f'<bdi dir="rtl" lang="he">{t}</bdi>'
H1=f'<div class="k">Before we start</div><h1>Log in to the client portal</h1><a class="url" href="{PORTAL}" target="_blank" rel="noopener">Client portal ↗</a><p>Click the link and enter your <b>username and password</b>. The same link is also in the <b>“Deposit instructions”</b> ({he("הוראות הפקדה")}) email you received from Clearshift.</p>'
N1='Log in to the client portal using the link in this guide, or the link in the Deposit instructions email, and enter your username and password.'
WA_ROWS=['On the summary page, click the <b>WhatsApp icon</b>','A <b>WhatsApp message</b> is sent to you for approval','In the message, tap <b>Approve</b>','You immediately get a message that the order was verified']
WA={'cap':'Illustration: how it looks in WhatsApp','acc':'Your name','dest':'The destination account','rate':'בנק ישראל שער יציג'}
N_WA='Now approve the order. On the summary page, click the WhatsApp icon, and a WhatsApp message is sent to you for approval. In the message, tap Approve, and you immediately get a message that the order was verified.'
N_VER='If you didn’t approve right away, you can verify later. In the Transactions menu, choose Verify Orders. The payment is not released until the order is verified.'
N_OK='Tick the two declarations, and click Place order. You can cancel free of charge until twelve forty-five pm, or until nine forty-five am on Fridays and holiday eves.'
TIP_FUND='We recommend an RTGS (<bdi dir="rtl" lang="he">זה&quot;ב</bdi>) or instant transfer, to the account details in the “Deposit instructions” email. The beneficiary name is your own.'
def li(items): return '<div class="k">All done!</div><h1>To sum up</h1>'+''.join(f'<div class="li"><b>{i+1}</b><span>{t}</span></div>' for i,t in enumerate(items))+'<p style="margin-top:14px">Any questions? Your Clearshift representative is happy to help.</p>'
def chips(c): return '<div class="chips">'+''.join(f'<span class="chip"><b>{i+1}</b>{x}</span>' for i,x in enumerate(c))+'</div>'
G={}
G['priv-simplepay-en']=dict(shell='world-en',steps_from='world-en',hero={
 0:'<div class="k">Quick guide · Client portal</div><h1>Converting shekels to foreign currency and transferring to a destination account abroad</h1><p>From logging in to a verified order — in four steps. On each screen you do the action, and only then move on.</p>'+chips(['Payment details','Summary','Approval','Completion']),
 1:H1,
 13:li(['New Order › Simple Pay: the destination account, the exact amount in the desired currency, and a payment note (full name in English or a reference)','Check the fee, rate and funding amount — and confirm','Click the WhatsApp icon, and approve in the message','Fund in shekels — before or after the order — and the transfer goes out'])},
 steps={
 4:dict(rows=[f'Under {he("עבור מי מיועד התשלום?")} (who is the payment for?) choose the <b>destination account</b> — the account the transfer goes to','The payment currency appears next to the beneficiary name']),
 5:dict(rows=['Enter the <b>exact amount</b> the third party should receive, <b>in the desired currency</b>','If the currency is dollars, enter the amount in dollars — and the same for other currencies. 50,000 in the example','You can choose to use the balance already in your account']),
 6:dict(rows=['In the <b>payment note</b>, write your <b>full name in English</b>, or a <b>reference</b> that helps the receiving side identify the transfer — if there is one',f'Then click <b>{he("הבא")}</b> (Next)']),
 7:dict(rows=['The <b>fee</b> for the transaction','The amount to pay in the currency you chose','The <b>recommended funding amount</b> — how many shekels to transfer']),
 10:dict(kick='Step 3 · Approval',title='Approve in WhatsApp',rows=WA_ROWS,wa=WA),
 11:dict(title='Fund it — and the transfer goes out',rows=['You can enter the order <b>before funding</b>, and of course after','Transfer the <b>recommended funding amount</b> to Clearshift','The transfer to the destination account goes out once the account is <b>fully funded</b>','At 15:30 on business days the Bank of Israel publishes the <b>representative rate</b> — the conversion is made at that rate, then the money is sent to the destination account and you get an email update'],tip=TIP_FUND),
 },say={
 0:'In this guide we convert shekels to the desired currency, and transfer it to a destination account abroad, in one action. On each screen you do the action, and only then move on.',
 1:N1,
 2:'On the home screen you see your balances in each currency, and any orders waiting for verification.',
 3:'In the top menu, click New Order, and choose Simple Pay — conversion and payment in one action.',
 4:'In the first step, choose who the payment is for — that is, the destination account the transfer goes to. The payment currency appears next to the beneficiary name.',
 5:'Enter the exact amount the third party should receive, in the desired currency. If the currency is dollars, enter the amount in dollars, and the same for other currencies. You can also choose to use a balance already in your account — just don’t use the same balance for several orders.',
 6:'In the payment note, write your full name in English, or a reference that helps the receiving side identify the transfer, if there is one. Then click Next.',
 7:'On the summary screen, check the fee for the transaction, the amount to pay in the currency you chose, and the recommended funding amount — that is, how many shekels to transfer.',
 8:'The shekel amount is calculated by the representative rate, whose publication date appears in the row. The breakdown shows an estimated cost, a margin of about two percent for the fee and rate movements, and your existing balance deducted. The margin usually stays in your balance for your next transaction.',
 9:N_OK,10:N_WA,
 11:'You can enter the order even before you transfer the money, and of course after. Transfer the recommended funding amount to Clearshift, and the transfer to the destination account goes out once the account is fully funded. At three thirty pm on business days, the Bank of Israel publishes the representative rate, and the conversion is made at that rate. Then the money is sent to the destination account, and you get an email update.',
 12:N_VER,
 13:'To sum up: open a Simple Pay order, choose the destination account, and enter the exact amount in the desired currency and the payment note. Check the details and confirm, approve in WhatsApp, and fund in shekels. Any questions? Your Clearshift representative is happy to help.'})
G['priv-sellgross-en']=dict(shell='world-en',steps_from='buynet',hero={
 0:'<div class="k">Quick guide · Client portal</div><h1>Transferring to a destination account abroad — Sell Gross (converting by the shekel amount you choose)</h1><p>You decide how many shekels to convert — and the third party receives the foreign currency that comes out of them. On each screen you do the action, and only then move on.</p>'+chips(['Payment details','Confirmation','Approval','Summary']),
 1:H1,
 12:li([f'New Order › Payments: currencies, and tick {he("ציין סכום ב: ILS")} (specify amount in ILS)','The destination account, amount in shekels, transfer purpose and note — and check the details','Click the WhatsApp icon, and approve in the message','Transfer the shekels — and the third party receives the foreign currency at the representative rate'])},
 steps={
 2:dict(kick='Opening an order',title='Start a new order',rows=['In the top menu: New Order','Choose <b>Payments</b>'],tip=f'Is the form showing in English? Click {he("עברית")} (Hebrew) at the top of the form.'),
 3:dict(kick='Step 1 · Payment details',title='Choose the currencies',rows=[f'Under <b>{he("שלם")}</b> (Pay) — the currency the third party receives, USD in the example',f'Under <b>{he("המר מ")}</b> (Convert from) — ILS, shekels']),
 4:dict(kick='Step 1 · Payment details',title='Tick “specify amount in ILS”',rows=[f'Below the currencies, tick <b>{he("ציין סכום ב: ILS")}</b> (specify amount in ILS)','From now on, the amount you enter is <b>in shekels</b> — how many shekels you want to convert'],tip='Without the tick, the amount you enter is in the currency the third party receives.'),
 5:dict(kick='Step 1 · Payment details',title='Choose the account and enter the amount',rows=[f'Under <b>{he("חשבון בנק")}</b> (Bank account) choose the third party’s <b>destination account</b>',f'Under <b>{he("סכום")}</b> (Amount) — how many shekels to convert, 10,000 in the example',f'Under <b>{he("מהות העברה")}</b> (Transfer purpose) — choose the reason for the transfer from the list']),
 6:dict(kick='Step 1 · Payment details',title='Note and funding',rows=[f'Under <b>{he("הערה למוטב")}</b> (Note to beneficiary) write the <b>third party’s name</b>, or <b>your full name</b> in English',f'Under <b>{he("פרטי מימון")}</b> (Funding details) choose where the shekels come from: your bank account, or an existing balance','You can attach a document, if you have one',f'Click <b>{he("הבא")}</b> (Next)']),
 7:dict(kick='Step 2 · Confirmation',title='Check the details',rows=['<b>Conversion details:</b> the shekel amount sold, and the currency the third party receives','The <b>fee</b> — included in the shekel amount you set','<b>Exchange rate:</b> the publication date of the representative rate used for the conversion'],tip='The foreign currency amount the third party receives is set by the representative rate, after deducting the fee.'),
 8:dict(kick='Step 2 · Confirmation',title='Confirm and place the order',rows=['<b>Recommended funding amount</b> — how many shekels to transfer. It shows zero in the example because the demo account already has a shekel balance','Tick the <b>two declarations</b>',f'Click <b>{he("בצע הזמנה")}</b> (Place order)'],tip='You can cancel free of charge until 12:45 pm, or until 9:45 am on Fridays and holiday eves.'),
 9:dict(kick='Step 3 · Approval',title='Approve in WhatsApp',rows=WA_ROWS,wa=WA,tip=None),
 10:dict(kick='Step 4 · Completion',title='Fund it — and the transfer goes out',rows=['You can enter the order <b>before funding</b>, and of course after','Transfer the <b>shekel amount you set</b> to Clearshift','The transfer goes out only once the account is <b>fully funded</b>','At 15:30 on business days the Bank of Israel publishes the <b>representative rate</b> — the shekels are converted at that rate, and the third party receives the resulting foreign currency. You get an email update'],tip=TIP_FUND),
 11:dict(kick='If you didn’t approve right away',title='Verifying later',rows=['In the Transactions menu choose <b>Verify Orders</b>','The payment is not released until the order is verified'],tip=None),
 },say={
 0:'In this guide you decide how many shekels to convert, and the third party receives the foreign currency that comes out of them, at the representative rate. On each screen you do the action, and only then move on.',
 1:N1,
 2:'In the top menu, click New Order, and choose Payments. If the form shows in English, you can switch to Hebrew at the top of the form.',
 3:'Choose the currencies. Under Pay, choose the currency the third party receives — dollars in the example. And under Convert from, choose shekels.',
 4:'Below the currencies, tick the box to specify the amount in shekels. From now on, the amount you enter is in shekels — how many shekels you want to convert. Without the tick, the amount is in the currency the third party receives.',
 5:'Under Bank account, choose the third party’s destination account. Under Amount, enter how many shekels to convert — ten thousand in the example. And under Transfer purpose, choose the reason for the transfer from the list.',
 6:'In the note to the beneficiary, write the third party’s name, or your full name in English. Under Funding details, choose where the shekels come from — your bank account, or an existing balance. You can attach a document, if you have one. Then click Next.',
 7:'Check the details: the shekel amount sold and the currency the third party receives, the fee, which is included in the shekel amount you set, and the date of the representative rate used for the conversion.',
 8:'The recommended funding amount shows how many shekels to transfer. It shows zero in the example, because the demo account already has a balance. '+N_OK,
 9:N_WA,
 10:'You can enter the order even before you transfer the money, and of course after. Transfer the shekel amount you set to Clearshift, and the transfer goes out once the account is fully funded. At three thirty pm on business days the representative rate is published, and the shekels are converted at that rate. The third party receives the amount in foreign currency, and you get an email update.',
 11:N_VER,
 12:'To sum up: open a Payments order, choose the currencies and specify the amount in shekels. Choose the destination account, and enter the amount, the transfer purpose and a note. Approve in WhatsApp, and transfer the shekels. Any questions? Your Clearshift representative is happy to help.'})
for nm,src,t0,s0 in [('priv-incoming-en','incoming-en','Money received from abroad — converting to shekels at the representative rate','Did you receive money from abroad into your Clearshift account? In this guide we convert the foreign currency that came in to shekels, at the representative rate. There is no fee on the conversion itself.'),
                     ('priv-incoming-spot-en','incoming-spot-en','Money received from abroad — converting to shekels at an instant rate (spot)','Did you receive money from abroad into your Clearshift account? In this guide we convert the foreign currency that came in to shekels, at an instant rate, without waiting for the representative rate to be published.')]:
    s=open(L+src+'.html').read(); H=json.loads(re.search(RX,s).group(4))
    h0=re.sub(r'<p>.*?</p>','<p>'+('Did you receive money from abroad into your Clearshift account? Here is how to convert the foreign currency to shekels'+(', at the representative rate.' if 'spot' not in nm else ' at an instant rate — without waiting for the representative rate.'))+'</p>',H['0'],count=1)
    G[nm]=dict(shell=src,steps_from=src,hero={0:h0,1:H1},steps={},say={0:s0,1:N1})
G['login-priv-en']=dict(shell='login-en',steps_from='login-en',hero={},steps={2:dict(rows=['The <b>ID number you registered with</b> — in the ID Number field','The <b>email address</b> registered with Clearshift — in the Email field','Click <b>Next</b>'])},
 say={2:'In the first step, enter the ID number you registered with at Clearshift, in the ID Number field, and the email address registered with us, in the Email field. Then click Next.'})
WIP='<div id="wip" style="position:fixed;top:0;left:0;right:0;z-index:60;background:#FFE8B3;color:#6b4a00;font:600 12.5px/1.2 system-ui,Arial;text-align:center;padding:5px 8px;direction:ltr">Under construction · no narration yet</div><style>body{padding-top:26px!important}</style>'
rec=[]
for name,g in G.items():
    shell=open(L+g['shell']+'.html').read(); m=re.search(RX,shell)
    src=open(L+g['steps_from']+'.html').read(); ms=re.search(RX,src)
    st=json.loads(ms.group(2)); H=json.loads(m.group(4)) if g['steps_from']==g['shell'] else {}
    for i,h in g['hero'].items(): H[str(i)]=h
    for i,ch in g['steps'].items(): st[i].update(ch)
    for i,x in enumerate(st):
        if x.get('ak') and g['steps_from']!=g['shell'] and i not in g['say']: raise SystemExit(f'{name} step {i} keeps foreign audio')
    for i,t in g['say'].items():
        st[i].pop('audio',None); st[i]['ak']=f'{name}:{i}'
        rec.append([f'cs-en-{name[:-3]}-{i}',t])
    s=shell[:m.start()]+m.group(1)+json.dumps(st,ensure_ascii=False)+m.group(3)+json.dumps(H,ensure_ascii=False)+m.group(5)+shell[m.end():]
    s=re.sub(r'(<body[^>]*>)',lambda mm:mm.group(1)+WIP,s,count=1)
    if name=='login-priv-en':
        s=re.sub(r'const NEXT=\{[^\n]*?\};','const NEXT='+json.dumps({"psp":["priv-simplepay-en.html","Guide: transferring to a destination account abroad ↗"],"psg":["priv-sellgross-en.html","Guide: transfer abroad — Sell Gross ↗"],"pin":["priv-incoming-en.html","Guide: money from abroad — converting to shekels ↗"],"pis":["priv-incoming-spot-en.html","Guide: money from abroad — instant rate ↗"]},ensure_ascii=False)+';',s,count=1)
        s=s.replace("{turkey:'t',","{privsimplepay:'psp',privsellgross:'psg',privincoming:'pin',privincomingspot:'pis',turkey:'t',")
    t=re.search(r'<title>([^<]*)</title>',s)
    open(L+name+'.html','w').write(s); print(name,len(st),t.group(1) if t else '')
json.dump(rec,open('/home/claude/priv/rec_en_priv.json','w'),ensure_ascii=False)
print(len(rec),'clips')
