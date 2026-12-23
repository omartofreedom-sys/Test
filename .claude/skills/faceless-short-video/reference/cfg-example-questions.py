OUTF='questions/build_questions.py'
NHOOK=12
HOOK=[(2, 'THREE QUESTIONS'), (3, 'that show if your kid'), (2, 'WILL BE OKAY'), (3, 'without you.')]
HOOKY=None
CH_SRC='''CH = [
 (12,"",-1),(3,"ASK THEM TONIGHT.",2),(8,"and pay close attention|TO THE LAST ONE.",32),
 (2,"QUESTION ONE.",2),(8,"",-2),(5,"if they have|NO IDEA...",32),(2,"THAT'S OKAY.",2),
 (7,"but it means they've|NEVER BEEN SHOWN",32),(4,"how money|GETS MADE.",32),
 (4,"picture them|AT 25...",32),(4,"only waiting|FOR SOMEONE",32),(3,"TO HIRE THEM.",2),
 (2,"THE FIX...",2),(4,"point out|PROBLEMS TOGETHER.",32),(3,"THE MESSY GARAGE.",2),(5,"the neighbor|WITH NO TIME",32),(4,"TO WALK THE DOG.",2),
 (2,"QUESTION TWO.",2),(7,"",-2),(6,"this is where kids|LEARN VALUE.",32),(5,"what their|TIME AND EFFORT",32),(2,"ARE WORTH.",2),
 (2,"THE FIX...",2),(3,"LET THEM GUESS.",2),(5,"then let them|TRY IT",32),(2,"FOR REAL.",2),
 (3,"AND QUESTION THREE.",2),(5,"the one that|REVEALS EVERYTHING.",32),(8,"",-2),
 (4,"if they say|\\"QUIT\\"...",32),(6,"that's the one|TO WORK ON.",32),
 (3,"because one day,",1),(4,"life|WON'T WORK OUT",32),(3,"THE FIRST TIME.",2),(5,"and you|WON'T BE THERE",32),(3,"TO FIX IT.",2),
 (2,"THE FIX...",2),(5,"when their first idea|FAILS,",32),(4,"help them|TRY AGAIN.",32),(2,"NOT RESCUE.",2),(1,"RETRY.",2),
 (7,"a kid who can answer|ALL THREE...",32),(3,"WILL BE OKAY.",2),(5,"with you|OR WITHOUT YOU.",32),
 (6,"get the ultimate|KIDS ENTREPRENEUR WORKBOOK",32),(2,"BUSINESS IDEAS,",2),(2,"FAIR PRICES,",2),(1,"CUSTOMERS,",2),(4,"and every|DOLLAR TRACKED.",32),
]
'''
BROLL_SRC='''BROLL = [
 ("noidea", find("if they have no idea"), find("if they have no idea")+6, 0),
 ("hire", find("picture them at"), find("picture them at")+10, 0),
 ("garage", find("point out problems"), find("the messy garage")+2, 0),
 ("dogwalk", find("the neighbor with"), find("the neighbor with")+8, 0),
 ("effort", find("what their time"), find("what their time")+6, 0),
 ("guess", find("let them guess"), find("let them guess")+2, 0),
 ("tryit", find("then let them try"), find("then let them try")+6, 0),
 ("fail", find("because one day"), find("because one day")+9, 0),
 ("again", find("help them try again"), find("help them try again")+6, 0),
 ("okay", find("with you or without"), find("with you or without")+4, 0),
 ("cover", find("get the ultimate"), find("get the ultimate")+5, 0),
 ("page", find("business ideas fair"), find("business ideas fair")+3, 0),
 ("track", find("customers and every"), find("customers and every")+4, 0.7),
]
'''
SFX_SRC='''sfx = [(f"{SFXDIR}/beep.mp3", W[find("what's a problem")][0], 0.22), (f"{SFXDIR}/beep.mp3", W[find("what would someone pay")][0], 0.22), (f"{SFXDIR}/beep.mp3", W[find("what would you do")][0], 0.22), (f"{SFXDIR}/knock.mp3", W[find("the first time and you")][0], 0.3), (f"{SFXDIR}/register.mp3", W[find("every dollar tracked")][0], 0.25)]
'''
EXTRA_SRC='''
q1=find("what's a problem you"); q2=find("what would someone pay"); q3=find("what would you do if")
question("Question 1 of 3", q1, 8, [(0,"WHAT'S A PROBLEM"),(3,"YOU COULD FIX"),(6,"FOR SOMEONE?")])
question("Question 2 of 3", q2, 7, [(0,"WHAT WOULD"),(2,"SOMEONE PAY YOU"),(5,"FOR THAT?")])
question("Question 3 of 3", q3, 8, [(0,"WHAT WOULD YOU DO"),(4,"IF IT"),(6,"DIDN'T WORK?")])
badge("1 / 3", W[q1+8][0], W[find("question two")][0]); badge("2 / 3", W[q2+7][0], W[find("and question three")][0]); badge("3 / 3", W[q3+8][0], W[find("a kid who can answer")][0])
'''
