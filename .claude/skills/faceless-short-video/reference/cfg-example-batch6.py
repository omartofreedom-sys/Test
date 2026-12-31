# Example only: the config generator for the six videos of 31 Dec 2026 - 2 Jan 2027 (run from the work folder).
# gencfg.py : writes <p>/cfg.py and <p>/plan.txt for the six videos from compact definitions
import re,json,sys
norm=lambda t:re.sub(r"[^a-z0-9]","",t.lower().replace("’","'"))
V={}
KEW=(5,"THE ULTIMATE|KIDS ENTREPRENEUR WORKBOOK",32); CMW=(5,"THE ULTIMATE|COUNTING MONEY WORKBOOK",32)
K2160="scale=2160:-2,crop=1080:1350"
# B: (card, "phrase", nwords, source, start, crop)
V['resolution']=dict(nh=11,hook=[(2,"SKIP YOUR KID'S"),(2,"NEW YEAR'S RESOLUTION."),(3,"Give them a"),(2,"BUSINESS INSTEAD.")],hy=[1075,1210,1345,1480],
 ch=[(3,"think about it.",1),(4,"most resolutions are|FORGOTTEN",32),(2,"BY FEBRUARY.",2),(2,"READ MORE.",2),(2,"EAT HEALTHY.",2),(5,"be nicer to|YOUR SISTER.",32),(3,"BUT A BUSINESS?",2),(2,"THAT'S SOMETHING",2),(4,"they can|SEE GROW.",32),
  (1,"JANUARY...",2),(3,"PICK ONE IDEA.",2),(2,"DOG WALKING.",2),(1,"BAKING.",2),(2,"SELLING DRAWINGS.",2),
  (1,"FEBRUARY...",2),(3,"SET A PRICE",2),(5,"and land the|FIRST CUSTOMER.",32),(1,"MARCH...",2),(3,"COUNT EVERY DOLLAR",2),(6,"and figure out|WHAT TO IMPROVE.",32),
  (2,"BY SUMMER...",2),(7,"your kid isn't just|KEEPING A PROMISE.",32),(4,"they're running|SOMETHING REAL.",32),(5,"with their|NAME ON IT.",32),
  (4,"and they learn what",1),(5,"no resolution|EVER TAUGHT THEM.",32),(4,"\"i can|START SOMETHING...",32),(4,"and see it|THROUGH.\"",32),(5,"that's the kind of goal",1),(4,"THAT CHANGES A KID.",2),(4,"not for a year.",1),(2,"FOR LIFE.",2),
  (1,"grab",1),KEW,(2,"BUSINESS IDEAS...",2),(2,"FAIR PRICES...",2),(1,"CUSTOMERS...",2),(4,"and every|DOLLAR TRACKED.",32)],
 b=[("trash","most resolutions are",6,9064795,12.2,"scale=1080:-2,crop=1080:1350:0:660"),("read","read more eat",2,8363629,1,""),("veg","eat healthy be",2,7783349,2,""),("sister","be nicer to your",5,7350549,5,""),
  ("grow","that's something they can",6,8499015,1,"scale=1080:-2,crop=1080:1350:0:0"),("dog","dog walking baking",2,5730882,5.5,""),("bake","baking selling",1,6943054,7,""),("draw","selling drawings february",2,8500940,1,""),
  ("cust","and land the first",5,6603836,5,""),("count","count every dollar and",3,6590513,1,""),("summer","by summer your kid",9,8385333,4,""),("real","they're running something real",4,3198438,1,"scale=1080:-2,crop=1080:1350:0:570"),
  ("climb","i can start something",8,5916201,6,""),("proud","that's the kind of",9,8799170,4,""),("cover","grab the ultimate kids",6,'c02',8.5,""),("page","business ideas fair prices",9,'c27',8,"")],
 sfx=[("whoosh","january pick",.18),("whoosh","february set",.18),("whoosh","march count",.18),("clink","dollar and figure",.3)],
 ex='''
a=find("january pick one"); b=find("february set a"); c=find("march count every"); d=find("by summer your")
''')
V['habits']=dict(nh=12,hook=[(2,"THREE MONEY HABITS"),(3,"your kid needs this year."),(2,"MOST PARENTS"),(2,"SKIP ONE.")],hy=[1055,1190,1325,1465],
 ch=[(4,"and it's the one",1),(3,"THAT MATTERS MOST.",2),(2,"HABIT ONE.",2),(6,"count it|BEFORE YOU SPEND IT.",32),(2,"EVERY TIME.",2),(5,"coins and bills,|OUT LOUD.",32),(5,"picture your kid|AT 25...",32),(2,"NEVER GUESSING",2),(4,"what's in|THEIR ACCOUNT.",32),
  (2,"HABIT TWO.",2),(3,"CHECK THE CHANGE.",2),(2,"EVERY PURCHASE.",2),(2,"EVERY TIME.",2),(6,"a kid who|CHECKS THE CHANGE...",32),(4,"grows into an adult",1),(4,"who checks|THE BILL.",32),
  (3,"AND HABIT THREE.",2),(5,"the one most|PARENTS SKIP.",32),(3,"TALK ABOUT MONEY",2),(2,"OUT LOUD.",2),(2,"AT DINNER.",2),(3,"IN THE CAR.",2),(3,"AT THE STORE.",2),(1,"CALMLY.",2),
  (3,"because when money",1),(4,"is never|TALKED ABOUT...",32),(5,"kids learn it's|SOMETHING SCARY.",32),(2,"SOMETHING SECRET.",2),(5,"and they carry|THAT SILENCE",32),(6,"into their own|HOMES ONE DAY.",32),
  (2,"THREE HABITS.",2),(2,"COUNT IT.",2),(2,"CHECK IT.",2),(3,"TALK ABOUT IT.",2),(4,"start them|THIS WEEK...",32),(5,"and watch|WHAT THEY BECOME",32),(3,"BY NEXT YEAR.",2),
  CMW,(5,"gives your kid|THE PRACTICE...",32),(2,"EVERY COIN,",2),(2,"EVERY BILL,",2),(3,"REAL STORE ACTIVITIES.",2),(3,"LINK IN BIO.",2)],
 b=[("cash","count it before you spend",6,5981348,0.3,"scale=1080:-2,crop=1080:1350:0:350"),("aloud","coins and bills out",5,12760335,2,""),("phone","picture your kid at",11,6534945,1,""),("buy","every purchase every time",4,13737126,1,""),("receipt","grows into an adult",8,7710751,1,""),
  ("dinner","at dinner in",2,5814427,3,"scale=1080:-2,crop=1080:1350:0:430,eq=contrast=1.25:gamma=1.45:saturation=1.15"),("car","in the car at",3,37452631,0.3,""),("store","at the store calmly",3,9096893,2,""),("scary","kids learn it's something",5,7078992,2,""),("secret","something secret and",2,34104738,1,""),
  ("alone","into their own homes",6,6381013,1,""),("grown","and watch what they",8,8188106,2.5,""),("cover","the ultimate counting money",5,'i01',0.3,""),("page","gives your kid the",5,'c19_build_total',1,""),("bills","every coin every bill",10,'bills',8,"")],
 sfx=[("whoosh","habit one count",.2),("whoosh","habit two check",.2),("whoosh","habit three the",.2),("beep","every purchase every",.16)],
 ex='''
n1=find("habit one count"); n2=find("habit two check"); n3=find("and habit three"); e=find("three habits count it")
''')
V['smartkids']=dict(nh=12,hook=[(2,"YOUR KID IS SMART."),(3,"But smart kids"),(2,"STILL GO BROKE."),(3,"Here's why.")],hy=[1055,1190,1325,1460],
 ch=[(3,"school teaches them",1),(5,"to solve problems|ON PAPER.",32),(6,"but money doesn't|LIVE ON PAPER.",32),(5,"it lives|AT THE REGISTER.",32),(4,"IN THE BANK APP.",2),(5,"in the moment someone says...",1),(4,"\"that'll be|$47.50.\"",32),
  (6,"picture a straight-A kid|AT 25.",32),(2,"GREAT JOB.",2),(2,"GREAT DEGREE.",2),(4,"and no idea where",1),(3,"THE PAYCHECK WENT...",2),(1,"AGAIN.",2),(5,"not because|THEY AREN'T SMART.",32),
  (5,"because nobody|EVER LET THEM",32),(4,"practice with|REAL MONEY.",32),(5,"smart is|KNOWING THE ANSWER.",32),(5,"money skills are|DOING IT...",32),(3,"OVER AND OVER,",2),(3,"until it's|AUTOMATIC.",32),(5,"so let them|PRACTICE NOW.",32),
  (2,"REAL COINS.",2),(2,"REAL BILLS.",2),(2,"REAL PRICES.",2),(4,"LET THEM COUNT IT.",2),(3,"PAY WITH IT.",2),(3,"COUNT THE CHANGE.",2),(5,"smart kids become|SECURE ADULTS...",32),(4,"when they|PRACTICE EARLY.",32),
  (5,"this is why we made",1),CMW,(4,"be the parent who",1),(4,"gave them|THE PRACTICE.",32)],
 b=[("school","school teaches them to",8,8616758,2,""),("register","it lives at the",5,9046234,2,""),("app","in the bank app",4,4872939,3,""),("till","that'll be forty-seven",4,9046254,5.0,"scale=1300:-2,crop=1080:1350:60:330"),("job","great job great",2,9365155,4,""),("degree","great degree and",2,8060928,2,""),
  ("broke","and no idea where",9,5756612,3,""),("bored","because nobody ever let",9,6935849,1,""),("answer","smart is knowing the",5,8088339,1,""),("piano","money skills are doing",11,9096892,4.6,""),("coins","real coins real",2,5651768,1,"scale=1080:-2,crop=1080:1350:0:285,eq=brightness=0.07:contrast=1.2:saturation=1.35"),("rbills","real bills real",2,5651586,1,"scale=1080:-2,crop=1080:1350:0:285,eq=brightness=0.07:contrast=1.15:saturation=1.2"),("prices","real prices let",2,9640192,1,""),
  ("payit","let them count it",7,9096881,1,""),("bike","when they practice early",4,14060323,2.3,""),("cover","this is why we",10,'m06',0.3,"")],
 sfx=[("beep","in the bank app",.16),("register","that'll be forty-seven",.2),("clink","coins real bills",.35)],
 ex='''
''')
V['lies']=dict(nh=10,hook=[(2,"THREE LIES"),(3,"kids believe about money."),(2,"THE THIRD ONE"),(2,"HURTS.")],hy=[1085,1215,1350,1485],
 ch=[(2,"LIE ONE.",2),(5,"\"money comes|FROM THE CARD.\"",32),(3,"to a kid,",1),(4,"THE CARD JUST WORKS.",2),(1,"FOREVER.",2),(2,"THE FIX...",2),(4,"pay with cash|SOMETIMES.",32),(5,"let them see|MONEY LEAVE.",32),
  (2,"LIE TWO.",2),(5,"\"rich people are|JUST LUCKY.\"",32),(4,"if kids believe that...",1),(3,"THEY NEVER TRY.",2),(2,"WHY BOTHER,",2),(4,"if it's|ALL LUCK?",32),(2,"THE FIX...",2),(4,"tell them|REAL STORIES.",32),(4,"people who|STARTED SMALL",32),(3,"and built|SOMETHING.",32),
  (3,"AND LIE THREE.",2),(4,"the one|THAT HURTS.",32),(6,"\"i'm too young|TO MAKE MONEY.\"",32),(3,"SO THEY WAIT.",2),(3,"FOR A JOB.",2),(2,"FOR PERMISSION.",2),(4,"for someone to say",1),(2,"THEY'RE READY.",2),(4,"and some kids wait",1),(3,"THEIR WHOLE LIVES.",2),
  (2,"THE FIX...",2),(5,"prove it wrong|THIS YEAR.",32),(2,"ONE IDEA.",2),(2,"ONE PRICE.",2),(2,"ONE CUSTOMER.",2),(5,"the moment your kid earns",1),(3,"their|FIRST DOLLAR",32),(3,"ON THEIR OWN...",2),(2,"THAT LIE",2),(3,"is gone|FOREVER.",32),(5,"and so is the limit",1),(4,"they put|ON THEMSELVES.",32),
  (1,"get",1),KEW,(2,"BUSINESS IDEAS...",2),(2,"FAIR PRICES...",2),(1,"CUSTOMERS...",2),(4,"and every|DOLLAR TRACKED.",32)],
 b=[("tap","to a kid the",8,8657611,7.2,"scale=1080:-2,crop=1080:1350:0:570"),("leave","let them see money",5,5921203,0,"scale=1600:-2,crop=1080:1350:300:1300"),("dice","rich people are just",5,6958303,3.3,""),("bother","why bother if it's",6,7572843,3,""),("craft","people who started small",4,39400602,2,""),("baker","and built something",3,34145048,3,""),
  ("young","i'm too young to",6,6952587,1,""),("train","for a job for",5,36558256,1,""),("life","and some kids wait",7,9902441,4,""),("idea","one idea one",2,6157151,19,"scale=1080:-2,crop=1080:1350:0:500"),("price","one price one",2,5924999,1,""),("customer","one customer the",2,6603827,6,""),
  ("dollar","their first dollar on",6,6590510,3,""),("run","and so is the",9,7106860,11,""),("cover","get the ultimate kids",6,'c09',2,""),("page","business ideas fair prices",9,'c15',20,"")],
 sfx=[("beep","the card just works",.22),("whoosh","lie one money",.2),("whoosh","lie two rich",.2),("whoosh","lie three the",.2),("clink","dollar on their",.3)],
 ex='''
n1=find("lie one money"); n2=find("lie two rich"); n3=find("and lie three"); e=find("and so is the limit")
a=find("pay with cash sometimes"); strike("\\"MONEY COMES FROM THE CARD.\\"", W[a][0], W[find("let them see money")][0], CAPY-225)
a=find("tell them real stories"); strike("\\"JUST LUCKY.\\"", W[a][0], W[find("people who started small")][0], CAPY-225)
a=find("prove it wrong this"); strike("\\"I'M TOO YOUNG.\\"", W[a][0], W[find("one idea one")][0], CAPY-225)
''')
TALLY='''
def tally(txt, t0, t1):
    e_ = sorted({t0, t1} | {x for _, u, v in bwin for x in (u, v) if t0 < x < t1})
    for u, v in zip(e_, e_[1:]): badge(txt, u, v, 540, 1440 if in_broll((u + v) / 2) else 232)
'''
V['better']=dict(nh=11,hook=[(3,"Your kid's first business"),(2,"WON'T MAKE MUCH."),(3,"It'll make"),(2,"SOMETHING BETTER.")],hy=[1055,1190,1325,1460],
 ch=[(2,"PICTURE IT.",2),(2,"A TEN-YEAR-OLD.",2),(3,"A FOLDING TABLE.",2),(3,"a handwritten|SIGN.",32),(6,"they made|$11 ALL DAY.",32),(2,"THAT'S IT.",2),(2,"$11.",2),(6,"but watch|WHAT ELSE THEY MADE.",32),
  (6,"they made eye contact|WITH STRANGERS...",32),(5,"and asked them|TO BUY.",32),(4,"they made|A PRICE...",32),(4,"and stuck|TO IT.",32),(4,"they made|A MISTAKE...",32),(6,"and fixed it|BY THE AFTERNOON.",32),(7,"and at the end of the day,",1),(5,"they made|ONE MORE THING.",32),
  (3,"A NEW BELIEF.",2),(5,"\"i can do|HARD THINGS.\"",32),(4,"that belief doesn't fit",1),(4,"IN A CASH BOX.",2),(7,"it shows up at their|FIRST INTERVIEW.",32),(4,"their first|BIG DECISION.",32),(5,"the day their|OWN FAMILY",32),(5,"needs them|TO BE BRAVE.",32),
  (2,"$11...",2),(6,"and a confidence|THAT LASTS FOREVER.",32),(5,"this is why we made",1),KEW,(4,"be the parent who",1),(3,"LET THEM START.",2)],
 b=[("table","a folding table a",3,8522879,1,""),("sign","a handwritten sign they",3,8706295,8.6,""),("ones","they made eleven dollars",6,6590508,2.0,""),("eye","they made eye contact",6,7667434,12,""),("price","they made a price",4,8705268,2,""),("fix","and fixed it by",6,7525486,3,""),("cape","i can do hard",5,9427863,6,"scale=1080:-2,crop=1080:1350:0:0"),
  ("interview","it shows up at",7,5438951,18.5,""),("home","their first big decision",4,7646400,1,""),("family","the day their own",10,29053224,1,""),("ride","and a confidence that",6,41351884,0,""),("page","this is why we",5,'c26',4,""),("cover","the ultimate kids entrepreneur",5,'c01',4,"")],
 sfx=[("register","eleven dollars all day",.2),("whoosh","they made eye contact",.18),("whoosh","they made a price",.18),("whoosh","they made a mistake",.18)],
 ex=TALLY+'''
a=find("they made eleven dollars"); b=find("they made eye contact"); c=find("they made a price"); d=find("they made a mistake"); e=find("and at the end of"); f=find("a new belief"); g=find("that belief doesn't fit")
''')
V['window']=dict(nh=12,hook=[(3,"Your kid's money habits"),(2,"START FORMING BY 7."),(3,"Most parents"),(2,"MISS IT.")],hy=[1055,1190,1325,1460],
 ch=[(4,"research from|CAMBRIDGE FOUND",32),(6,"kids begin forming|CORE MONEY HABITS",32),(3,"BY AGE 7.",2),(1,"SEVEN.",2),(4,"that's before most kids",1),(4,"ever get|AN ALLOWANCE.",32),(4,"before most parents think",1),(4,"money talks|EVEN MATTER.",32),
  (4,"so while we wait...",1),(3,"they're already|LEARNING.",32),(4,"from the|CARD TAPS.",32),(6,"from the|\"CAN I HAVE IT.\"",32),(3,"FROM WATCHING US.",2),(3,"THE GOOD NEWS?",2),(4,"it's not|TOO LATE.",32),(7,"it's just|THE BEST TIME TO START.",32),(2,"HERE'S HOW.",2),
  (7,"let them handle|REAL COINS AND BILLS.",32),(6,"let them count|BEFORE THEY SPEND.",32),(6,"let them pay|AT THE REGISTER",32),(4,"and count|THE CHANGE.",32),(1,"ask...",1),(4,"\"IS IT WORTH IT?\"",2),(2,"SMALL MOMENTS.",2),(2,"EVERY WEEK.",2),
  (5,"because the habits they build",1),(4,"AT 6 AND 7...",2),(5,"are the ones they carry",1),(2,"AT 30.",2),CMW,(3,"makes it|EASY...",32),(2,"EVERY COIN,",2),(2,"EVERY BILL,",2),(3,"REAL STORE ACTIVITIES.",2),(3,"LINK IN BIO.",2)],
 b=[("cam","research from cambridge found",10,41547814,1,""),("candles","by age seven seven",4,8100969,1,""),("allow","ever get an allowance",4,8385510,1,""),("talks","before most parents think",8,12750788,1,""),
  ("taps","from the card taps",4,9046233,3,""),("want","from the can i",6,6950977,1,""),("watching","from watching",3,6616456,1.9,"scale=1400:-2,crop=1080:1350:320:1130"),("plant","it's just the best",7,37562759,3,""),("coins","let them handle real",7,7710775,3.5,"scale=1080:-2,crop=1080:1350:0:480"),("pay","let them pay at",10,13737159,1,""),
  ("walk","small moments every week",4,7939011,3.4,"scale=1900:-2,crop=1080:1350:130:1080"),("bike","because the habits they",9,8747877,1,""),("grown","are the ones they",7,38057512,1,""),("cover","the ultimate counting money",5,'o07',2.5,""),("page","makes it easy every",13,'coins_equal',2,"")],
 sfx=[("whoosh","seven that's before",.2),("beep","card taps from",.22),("whoosh","here's how let",.2),("clink","coins and bills let",.3)],
 ex='''
a=find("research from cambridge"); b=find("that's before most kids")
badge("{\\\\fs40\\\\b0}Source: University of Cambridge / Money Advice Service, 2013", W[a][0], W[b][0], 540, 1428)
a=find("let them handle real"); b=find("let them count before"); c=find("let them pay at"); d=find("ask is it worth"); e=find("small moments every week")
''')
for p,v in V.items():
    sn=[norm(x) for x in re.findall(r"[A-Za-z0-9'’\-]+",open(p+'/script.txt').read())]; W=json.load(open(p+'/words_fix.json'))
    tot=v['nh']+sum(c[0] for c in v['ch']); assert tot==len(sn),(p,tot,len(sn))
    # each caption chunk against its script words, printed for a proof-read
    i=v['nh']
    if '-v' in sys.argv:
        for n,t,s in v['ch']: print(p,'|',' '.join(sn[i:i+n]),'|',t); i+=n
    def find(s):
        s=[norm(x) for x in s.split()]; h=[i for i in range(len(sn)) if sn[i:i+len(s)]==s]; assert len(h)==1,(p,s,h); return h[0]
    B='BROLL = [\n'; plan=[]; last=-1
    for name,ph,n,src,st,crop in v['b']:
        i=find(ph); assert i>last,(p,name); last=i+n-1; B+=f' ("{name}", {i}, {i+n-1}, 0),\n'
        d=(W[i+n]['s'] if i+n<len(W) else W[-1]['e']+1.2)-W[i]['s']; plan.append(f'{p}|{name}|{src}|{st}|{d+.35:.2f}|{crop}')
    if v['b'][-1][1] in('business ideas fair prices','every coin every bill','makes it easy every'): B=B.rstrip(',\n').rsplit(', 0)',1)[0]+', 1.15),\n'
    B+=']\n'
    sx='sfx = ['+', '.join(f'(f"{{SFXDIR}}/{f}.mp3", W[find("{ph}")][0], {vol})' for f,ph,vol in v['sfx'])+']\n'
    for f,ph,vol in v['sfx']: find(ph)
    ch='CH = [\n (%d,"",-1),\n'%v['nh']+''.join(' '+repr(c)+',\n' for c in v['ch'])+']\n'
    open(p+'/cfg.py','w').write('\n'.join([f"OUTF='{p}/build_{p}.py'",f"NHOOK={v['nh']}",f"HOOK={v['hook']!r}",f"HOOKY={v['hy']!r}",f"CH_SRC={ch!r}",f"BROLL_SRC={B!r}",f"SFX_SRC={sx!r}",f"EXTRA_SRC={v['ex']!r}"])+'\n')
    open(p+'/plan.txt','w').write('\n'.join(plan)+'\n'); print(p,'ok',len(plan),'cards',[x.split('|')[1]+' '+x.split('|')[4] for x in plan])
