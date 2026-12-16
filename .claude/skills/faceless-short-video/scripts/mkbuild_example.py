import re,sys
src=open('saving/build_saving3.py').read()
def sub(a,b,new,s):
    i=s.index(a); j=s.index(b,i)
    return s[:i]+new+s[j:]
def make(out,CH,BR,HOOK,SFX):
    s=src
    s=sub("CH = [\n","CH = [c for c in CH",CH+"\n",s)
    s=sub("iBills = find","bwin = []",BR+"\n",s)
    s=sub("_he = ts(W[7][0])","open(f\"{D}/caps.ass\"",HOOK+"\n",s)
    s=sub("sfx = [(f\"{SFXDIR}/register.mp3\"","\nif WHIP:",SFX,s)
    open(out,'w').write(s)

# ---------------- Grandpa: Silence ----------------
make('silence/build_silence.py',
'''CH = [
 (11,"",-1),(2,"IT'S SILENCE.",2),(3,"silence|ABOUT MONEY",32),(4,"NO TALKS AT DINNER",2),(4,"no counting change together",1),
 (3,"no explaining why",1),(5,"WE WAIT FOR SOME THINGS",2),(5,"it costs|NOTHING RIGHT NOW",32),(4,"but your kid pays",1),(3,"FOR IT LATER",2),
 (4,"at 20, when the",1),(7,"first credit card|COMES IN THE MAIL",32),(4,"AND NOBODY EXPLAINED IT",2),
 (6,"at 25, when the|PAYCHECK DISAPPEARS",32),(7,"and they don't know|WHERE IT WENT",32),
 (5,"at 30, when they're sitting",1),(5,"AT THEIR OWN KITCHEN TABLE",2),(4,"staring at bills|ALONE.",32),
 (4,"now imagine|THE OPPOSITE",32),(4,"A PARENT WHO TALKS",2),(6,"who counts coins|AT THE TABLE",32),(2,"who says,",1),(5,"LET'S FIGURE THIS OUT TOGETHER",2),
 (7,"that costs|A FEW MINUTES A WEEK",32),(6,"and it pays your kid back",1),(6,"for the rest|OF THEIR LIFE",32),
 (5,"this is why we made",1),(5,"THE ULTIMATE|COUNTING MONEY WORKBOOK",32),(4,"be the parent who",1),(3,"BROKE THE SILENCE",2),
]''',
'''iDin = find("no talks at dinner"); iChg = find("no counting change together"); iWait = find("no explaining why we wait")
iMail = find("first credit card comes"); iPay = find("the paycheck disappears"); iBill = find("at their own kitchen table")
iTalk = find("a parent who talks"); iCoin = find("who counts coins"); iFig = find("let's figure this out")
iMin = find("that costs a few minutes"); iWhy = find("this is why we made")
BROLL = [
 ("dinner",   iDin,  iDin + 3,  0.0),   # Pexels 8051382 family eating, quiet table
 ("change",   iChg,  iChg + 3,  0.0),   # Pexels 6326863 hands sorting bills on a table
 ("wait",     iWait, iWait + 7, 0.0),   # Pexels 30765045 toy-store aisle
 ("mail",     iMail, iMail + 10, 0.0),  # Pexels 7317430 hands opening an envelope, card inside
 ("paycheck", iPay,  iPay + 9,  0.0),   # Pexels 6353331 empty wallet
 ("bills",    iBill, iBill + 8, 0.0),   # Pexels 7247817 woman alone with papers
 ("talk",     iTalk, iTalk + 3, 0.0),   # Pexels 7123774 mother and daughter at the table
 ("coins",    iCoin, iCoin + 5, 0.0),   # Pexels 13736697 hands counting coins at a table
 ("together", iFig,  iFig + 4,  0.0),   # Pexels 7574514 mother and daughter working it out
 ("page",     iMin,  iMin + 6,  0.0),   # Counting Money workbook page (clips/c19_build_total)
 ("cover",    iWhy,  iWhy + 9,  0.0),   # Counting Money workbook cover (clips/cover_sky)
]''',
'''_he = ts(W[11][0])
ev = [f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\\\pos(540,1190)}}{{\\\\fnOswald\\\\b1\\\\i0\\\\fs118}}THE MOST EXPENSIVE",
      f"Dialogue: 0,0:00:00.00,{_he},T3,,0,0,0,,{{\\\\pos(540,1310)}}{{\\\\fnPlayfair Display\\\\b0\\\\i1\\\\fs104}}thing you can give your kid",
      f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\\\pos(540,1440)}}{{\\\\fnOswald\\\\b1\\\\i0\\\\fs118}}IS FREE."] + ev''',
'''sfx = [(f"{SFXDIR}/clink.mp3", W[iCoin + 2][0], 0.45), (f"{SFXDIR}/beep.mp3", W[iWhy + 5][0], 0.3)]''')

# ---------------- Auntie: Toys ----------------
make('toys/build_toys.py',
'''CH = [
 (11,"",-1),(5,"think about|LAST YEAR'S GIFTS",32),(3,"how many are",1),(4,"STILL BEING PLAYED WITH?",2),(3,"most toys are",1),(3,"FORGOTTEN BY FEBRUARY",2),
 (5,"but some gifts change how",1),(5,"A KID SEES THE WORLD",2),(3,"like the moment",1),(3,"a 10-year-old|REALIZES",32),(6,"I can|MAKE MY OWN MONEY",32),
 (3,"it starts small",1),(3,"A LEMONADE STAND",2),(2,"in spring",1),(4,"WASHING A NEIGHBOR'S CAR",2),(4,"selling something|THEY MADE",32),
 (4,"THEY SET THE PRICE",2),(5,"talk to a|REAL CUSTOMER",32),(3,"COUNT EVERY DOLLAR",2),(3,"that comes in",1),
 (3,"and something clicks",1),(7,"that no toy could|EVER GIVE THEM",32),(1,"CONFIDENCE.",2),(1,"INDEPENDENCE.",2),(3,"the feeling of...",1),(4,"I DID THIS MYSELF",2),
 (4,"that feeling doesn't get",1),(4,"LOST UNDER THE BED",2),(5,"it grows up|WITH THEM",32),(4,"INTO THEIR FIRST JOB",2),(3,"THEIR FIRST BUSINESS",2),
 (7,"the family they'll|PROVIDE FOR ONE DAY",32),(4,"this Christmas, give them",1),(3,"SOMETHING THAT LASTS",2),
 (5,"THE ULTIMATE|KIDS ENTREPRENEUR WORKBOOK",32),(4,"business ideas, fair prices",1),(5,"customers, and|EVERY DOLLAR TRACKED",32),(3,"LINK IN BIO",2),
]''',
'''iGift = find("think about last year's"); iMany = find("how many are still"); iOwn = find("i can make my own money")
iLem = find("a lemonade stand in spring"); iCar = find("washing a neighbor's car"); iMade = find("selling something they made")
iPrice = find("they set the price"); iCnt = find("count every dollar that"); iJob = find("into their first job")
iBiz = find("their first business"); iFam = find("the family they'll provide"); iXmas = find("this christmas give them")
iBook = find("the ultimate kids entrepreneur"); iIdeas = find("business ideas fair prices")
BROLL = [
 ("gifts",   iGift,  iGift + 4,  0.0),   # Pexels 35182425 tree with a pile of wrapped gifts
 ("played",  iMany,  iMany + 12, 0.0),   # Pexels 3678297 girl leaves her toys (through "February")
 ("money",   iOwn,   iOwn + 5,   0.0),   # Pexels 6266251 hands counting bills
 ("lemon",   iLem,   iLem + 4,   0.0),   # Pexels 8541074 "Fresh homemade lemonade" sign
 ("car",     iCar,   iCar + 3,   0.0),   # Pexels 4863282 hand washing a car (landscape, centre crop)
 ("made",    iMade,  iMade + 3,  0.0),   # Pexels 7003268 boy holding a tray he decorated
 ("price",   iPrice, iPrice + 8, 0.0),   # Pexels 6590509 $20 bills
 ("count",   iCnt,   iCnt + 5,   0.0),   # Pexels 7735919 hands counting dollars
 ("job",     iJob,   iJob + 3,   0.0),   # Pexels 6201679 flipping a shop sign to OPEN
 ("biz",     iBiz,   iBiz + 2,   0.0),   # Pexels 7288127 young owner packing an order
 ("family",  iFam,   iFam + 6,   0.0),   # Pexels 6951066 mother and daughter on the couch
 ("xmas",    iXmas,  iXmas + 6,  0.0),   # Pexels 6098990 wrapping a present
 ("cover",   iBook,  iBook + 4,  0.0),   # Drive Clip 15 cover on white table
 ("pages",   iIdeas, iIdeas + 8, 0.0),   # Drive Clip 17 business ideas flip-through
]''',
'''_he = ts(W[11][0])
ev = [f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\\\pos(540,1130)}}{{\\\\fnOswald\\\\b1\\\\i0\\\\fs118}}YOUR KID DOESN'T NEED",
      f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\\\pos(540,1265)}}{{\\\\fnOswald\\\\b1\\\\i0\\\\fs118}}MORE TOYS",
      f"Dialogue: 0,0:00:00.00,{_he},T2,,0,0,0,,{{\\\\pos(540,1400)}}{{\\\\fnOswald\\\\b1\\\\i0\\\\fs118}}THIS CHRISTMAS.",
      f"Dialogue: 0,0:00:00.00,{_he},T3,,0,0,0,,{{\\\\pos(540,1530)}}{{\\\\fnPlayfair Display\\\\b0\\\\i1\\\\fs104}}they need this"] + ev''',
'''sfx = [(f"{SFXDIR}/clink.mp3", W[iCnt][0], 0.45), (f"{SFXDIR}/register.mp3", W[iBiz][0], 0.35), (f"{SFXDIR}/beep.mp3", W[iBook][0], 0.3)]''')
