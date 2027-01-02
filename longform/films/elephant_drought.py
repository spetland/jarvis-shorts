# The 1993 Tarangire drought.  Main source: Foley, Pettorelli & Foley 2008, Biology Letters, pmc.ncbi.nlm.nih.gov/articles/PMC2610102
TITLE="1 in 5 Baby Elephants Died. Did Grandma Know the Way Out?"
AMB="wind"; TIMELINE=(9,"9 MONTHS OF DROUGHT")
MOODS={"open":"dark","Month 1":"warm","Month 2":"hope","Month 4":"tense","Month 5":"dark","Month 6":"warm","Month 7":"dark","Month 9":"hope"}
# colour drains away month by month, the past is old film, and colour floods back with the rain
LOOKS={"open":"ember","Month 1":"gold","Month 2":"rose","Month 4":"rust","Month 5":"midnight","Month 6":"violet","Month 7":"memory","Month 9":"storm"}
GRADE={"17848790":"eq=brightness=-.10:contrast=1.12:saturation=.9","40440639":"eq=contrast=1.06:saturation=1.1,colorbalance=rm=.05:bm=-.06","40525111":"eq=contrast=1.08:saturation=1.1,colorbalance=rm=.05:bm=-.06","39675274":"colorbalance=gm=-.08:rm=.05","34349082":"colorbalance=bs=-.10:bm=-.08:rm=.05","17593043":"eq=saturation=.72","17593087":"eq=saturation=.72","37219183":"colorbalance=rm=.04:bm=-.05"}
for _i in("11760745","11760747","11760749","11760750","11760753","11760754","11760783","11760785","11760786","11760787","11760788","11760790","11760744"): GRADE[_i]="eq=brightness=.03:contrast=1.12:saturation=.92"
CUT=dict(i="37219183",t=.5)
GFX=dict(
 title=dict(kind="title",id="17848790",ss=0,crop=(1,.5,.5),cutout=False,text="SHE REMEMBERED",sub="The drought that tested every elephant mother",note="Told with footage of many different elephants, some filmed in parks and zoos",size=330,y=150,suby=590,dim=.42),
 crowd=dict(kind="crowd",total=81,lost=16,fill="@calves In a normal",turn="@This time",id="33660358",ss=3,cut=[("37219183",.5),("37219183",1.5),("37219183",2.6)],before="calves",after="died",note1="21 elephant families, Tarangire National Park",note2="About 1 in 5, in nine months. In a normal year it is about 1 in 50"),
 rain=dict(kind="meter",id="11760745",ss=1,crop=(1,.5,.5),max=30,tick=5,to=2.2,dec=1,at="@just over",x=420,anchor="l",size=430,label="Inches of rain in nine months",source="A normal year there brings about 26 inches",count=1.6),
 clans=dict(kind="versus",a=dict(id="32536851",ss=2,crop=(1.9,.12,.66),big="11 OF 27",small="calves died: clan that mostly stayed"),b=dict(id="17848790",ss=2,crop=(1.5,.42,.80),big="5 OF 54",small="calves died: clans that mostly left"),head="Stay or walk",first="@It lost eleven",turn="@They lost five"),
 lions=dict(kind="big",id="38919512",ss=0,crop=(1,.5,.5),to=23,at=.5,suf="%",label="Of recorded lion kills were elephant calves",source="Hwange National Park, Zimbabwe, 1998 to 2004",size=560,y=60),
 age=dict(kind="big",id="11760750",ss=0,crop=(1,.5,.5),text="45",label="The oldest matriarch in the study",source="Age in 1993, estimated by researchers",size=520,x=1500,y=170,ly=800),
 pop=dict(kind="lights",id="33660356",ss=2,frm=226,to=498,each=1,turn="@grew from",before="Elephants in the study group",after="Elephants in the study group",key="Each light is one elephant"),
 family=dict(kind="strip",shots=[("40525111",8,1.2,.72,.42),("33084727",3,1,.5,.4),("42033962",5,1,.5,.35)],ats=["@Aunts","@sisters","@and cousins"],caps=["Aunts","Sisters","Cousins"]),
 dry=dict(kind="strip",shots=[("41957330",3,1,.5,.5),("31378767",2,1,.5,.55),("11760753",3,1.2,.5,.6),("37533724",10,1.3,.5,.5)],ats=["@The green","@Then the grass","@Then the small pools","@and the mud turns"],caps=["Green","Grass","Pools","Stone"],colors=("7CF29A","FFC93C","FF8A3C","FF4D3A")),
 two=dict(kind="wipe",id="33660369",ss=1,to=60,label="Fewer savanna elephants",source="Drop of at least 60% over 50 years. IUCN, 2021"),
)
# ---- HOOK
b("In nine months, one in five of these babies will be dead.","40440639@0,1.55,.66,.70",.25,"HOOK|One in five will die",fx="pulse")
b("It starts with something simple. The rain stops.","37533724@1 11760747@2,1.2,.45,.45",.25,"HOOK|The rain stops",fx="pulse")
b("And their mothers have to choose. Stay near the water they knew. Or walk their babies out into the dust.","11760754@4,1,.5,.55 12596712@8.5,1.5,.62,.62 17848790@1,1.35,.30,.68",.35,fx="pulse")
b("Most of one clan stayed. They lost eleven babies. Most of two other clans walked. They had twice as many babies, and lost five.","40440639@13,1.5,.72,.75;1.2 29171868@4,1.6,.35,.55",.4,fx="pulse",ov="WORDS|They lost eleven babies")
b("So how did they know where to go? The answer may have been hidden inside one very old elephant, and something she saw when she was a child.","42034119@0,1,.5,.28 17199606@4,1,.5,.5",.5,fx="pulse")
b("This is the true story of the elephants who walked away.","G:title",1.9)
# ---- MONTH 1
b("June, 1993. Northern Tanzania. This is Tarangire, a place of red earth, old trees, and elephants.","33660356@1 33660351@1",.5,ch=("Month 1","The rain stops",1))
b("The rains have ended, and nobody is worried. The dry season comes every year.","11434040@12,1.2,.5,.5 7499056@2",.45)
b("Somewhere in the grass, a calf is holding on to the only safe place she knows. The space beneath her mother.","11760785@3,1.25,.5,.66 11760786@10,1.2,.5,.68",.6)
b("She has already waited a long time to be here. An elephant mother is pregnant for twenty two months, the longest of any mammal alive.","13044074@12 42033962@1,1,.5,.35",.5)
b("At birth, a calf weighs about two hundred and sixty pounds. Within minutes, she is trying to stand.","17593043@1,1.7,.34,.72 17593043@10,1.7,.52,.62",.45)
b("And from that first day, she is never really alone. Aunts, sisters and cousins close in around her. If she cries, they all come.","17593087@1,1.3,.5,.45 G:family;1.2 7499056@10,1.5,.42,.6",.5)
b("But she is about to grow up in the worst dry season in more than thirty years.","18658617@0 11760747@20,1.35,.6,.5",.6,ov="WORDS|the worst dry season")
# ---- MONTH 2
b("The first thing a baby elephant has to solve is her own nose.","37219183@0,1.15,.5,.5",.45,ch=("Month 2","A trunk she can't use",2))
b("A trunk can lift a log or pick up a single leaf. But it has to be learned. At first, hers just swings about, and gets in the way.","42034119@13,1,.5,.35 34349082@1,1,.5,.60;1.1",.45)
b("So she doesn't drink with it. She lifts it out of the way, and drinks her mother's milk with her mouth. More than two gallons, every day.","40440639@6.5,1.5,.66,.68 11760786@2,1.5,.5,.70",.5)
b("It will be months before she can feed herself. And she won't be fully weaned until she is over two years old.","34349082@12,1,.5,.58 11760783@1,1.9,.12,.55",.45)
b("Which means everything depends on one thing. Her mother has to keep making milk. And for that, her mother needs grass, and water.","3842814@17,1,.5,.5 30024337@1",.5,ov="WORDS|one thing")
b("Week after week, the sky stays blue.","11025493@0",1.2,ch=("Month 4","The ground cracks",4),fx="quiet")
# ---- MONTH 4
b("In nine months, just over two inches of rain falls on Tarangire.","G:rain",1.2,ch=None)
b("The green goes first. Then the grass. Then the small pools, one after another, turn to mud, and the mud turns to stone.","G:dry",.9)
b("When the surface dries, elephants have a trick almost no other animal can copy. They dig.","11760753@14,1.5,.4,.6 11760749@8,1.2,.6,.60",.45,"Elephant wells|Up to three feet deep")
b("They find an old riverbed, loosen the sand with their feet and tusks, and scoop it out with their trunks, until water seeps in from below.","18658909@1,1.4,.62,.6 11760745@20,1.4,.5,.5",.45)
b("And when they're done, other animals come to drink there too. In a drought, an elephant can keep half the neighborhood alive.","11760750@27 11760753@20,1.9,.45,.72",.5)
b("But water isn't enough. You can't eat water. And around every drinking place, the food is disappearing.","32858288@1,1.18,.42,.55 11760750@10",.5)
b("So the mothers walk farther every day to eat. And the calves have to walk with them.","12596712@0 17848790@6,1.3,.38,.66",.45)
b("Mile after mile, on legs that are only a few months old.","12596712@16,2.2,.2,.45 17848790@8,1.9,.30,.72",.9,fx="quiet")
# ---- MONTH 5
b("And something has noticed.","34970161@2,1,.6,.52",.7,ch=("Month 5","Something is watching",5),fx="pulse")
b("A grown elephant has almost nothing to fear from a lion. A tired calf is different.","38919512@5.5 11760785@13,1.5,.5,.68",.45,fx="pulse",ov="WORDS|A tired calf is different")
b("Researchers in Zimbabwe followed lions through years of drought. Almost a quarter of the kills they recorded were elephants. Every single one was a calf.","11760744@18,1.15,.5,.35;.6 G:lions",.7,fx="pulse")
b("It wasn't that the lions got braver. In dry years, herds may have to travel so far between food and water that a little one can fall behind.","37249708@1,1,.5,.5 11760783@5,2.4,.1,.6",.5,fx="pulse")
b("So when the matriarch hears a lion, she has seconds to decide what it means.","40525111@6,1.3,.75,.45",.5,fx="pulse")
b("Scientists in Kenya tested this. They hid a speaker, played recorded roars to elephant families, and watched what the leaders did.","27216120@1 12419429@6",.45)
b("Families with younger leaders often under reacted to male lions, the ones most able to bring down a calf. But the oldest matriarchs, those past sixty, stopped. They listened longer. And they pulled the family together, with the babies in the middle.","11760787@6,1,.5,.40 12419429@1,1.3,.5,.5 7499056@12,1.5,.5,.6",.6)
b("They had heard that sound before. And they remembered it.","40525111@15,1.7,.78,.38",1.0,fx="quiet",ov="WORDS|they remembered it")
# ---- MONTH 6
b("By now, the families of Tarangire have reached the question that will decide everything.","33660357@2 11434040@20,1.3,.5,.5",.5,ch=("Month 6","Stay, or walk?",6))
b("Scientists were following twenty one families there, in three great clans. Between them, they had eighty one calves. In a normal year, about two in every hundred would die. This time, it was sixteen.","G:crowd",1.0)
b("If you stay in the park, you know where the water is. But the food is running out. If you leave, you walk into land where a wrong turn could cost you your baby.","32536851@0,1.2,.5,.55 33660428@1 37085804@20",.55,ov="WORDS|a wrong turn")
b("Most of one clan stayed.","28830333@10,1,.5,.40",.5)
b("Most families in the other two clans turned their backs on the river, and disappeared.","12596723@8,1.3,.6,.55 33660367@1,1.7,.44,.44",.8)
b("The clan that stayed had twenty seven calves. It lost eleven. The clans that left had fifty four. They lost five.","G:clans",1.3)
b("And here is the strange part. They weren't going to their usual wet season home. There was no permanent water there. They were going somewhere else.","33660372@1 33660354@1 31223126@4",.6)
b("So who told them where to go?","17199606@1,1.5,.55,.35",1.2,fx="quiet",ov="WORDS|who told them")
# ---- MONTH 7
b("To find the answer, you have to go back thirty five years.","9773765@1",.5,ch=("Month 7","The last great drought",7))
b("Between 1958 and 1961, a drought just as terrible had struck this same land.","11025493@6 37533724@20",.5)
b("Almost every elephant alive in 1993 was too young to remember it. But not all of them.","11760790@2,1.3,.5,.57 11760787@15,1.2,.5,.4",.5)
b("The oldest matriarch was about forty five. So in the last great drought, she would have been a child of ten, walking behind her own mother.","G:age;1.3 11760783@12,1.9,.15,.55",.7)
b("The two clans that mostly left still had elephants who were at least five years old back then. The clan that mostly stayed had none.","31223126@20 32756261@1,1,.5,.55",.6)
b("The researchers believe those old females may have been following a memory. A path to food and water that they had walked once, as calves, more than thirty years before.","3842814@24,1.2,.5,.45 17593087@12,1.5,.5,.45 11434040@2,1.5,.35,.5",.8,ov="WORDS|following a memory")
b("They're careful about it. One drought can't prove it, and other things could have played a part. But it would explain how those families knew where to go.","35062119@0 33660365@1",.6)
b("So why did the other clan have nobody old enough to ask?","40525111@1,1.6,.25,.45",.9,fx="quiet",ov="WORDS|nobody old enough to ask")
b("Because of us.","3842815@5,1.5,.28,.55",.9,fx="quiet look:crimson",ov="WORDS|Because of us")
b("Through the nineteen seventies and eighties, poachers came for ivory. They wanted the biggest tusks. And the biggest tusks belong to the oldest elephants.","11760750@15,1.3,.62,.5 35062119@3,2,.85,.55",.5,fx="look:crimson",ov="WORDS|poachers came for ivory")
b("They thought they were only taking ivory. They were also taking the map.","27216120@8,1.8,.5,.5 9773765@6",1.2,fx="look:crimson",ov="WORDS|taking the map")
# ---- MONTH 9
b("For the calf who stayed close to her mother, the days all look the same now. Walk. Rest. Walk.","17848790@3,1.5,.42,.70 40440639@2.5,1.5,.66,.68",.5,fx="look:storm")
b("When she lies down, they don't leave her. They stand over her, and make shade with their own bodies.","40440639@11.3,1.15,.60,.62",1.3,fx="quiet look:storm",ov="WORDS|they don't leave her")
b("Then, in February, the wind changes.","36245721@0 10585382@0",.6,ch=("Month 9","The smell of rain",9))
b("And after nine months, it rains.","39321984@1;.9 9632864@3",2.2,fx="rain",ov="WORDS|it rains")
b("Within days, the brown land starts to turn green.","18197399@6 16320007@0",.5,fx="look:emerald bloom:1.2")
b("The families that walked away come home. Most of them still have their babies.","18197399@14,1.5,.5,.45 7499056@6,1.4,.45,.62",.7,fx="look:emerald")
b("And then something wonderful happened. With the poaching slowed and the rains back, one group of families the scientists kept counting grew from two hundred and twenty six elephants, to four hundred and ninety eight.","11292865@8,1.3,.42,.42;.7 G:pop",1.0,fx="look:emerald")
b("Across Africa, the news is harder. Savanna elephants have fallen by at least sixty percent in fifty years.","G:two",.9,fx="look:sunset")
b("And now we know what really disappears when an old one is lost. Not just one animal. The way to the water.","13683090@20 11760788@5,1.3,.5,.54",.6,fx="look:emerald",ov="WORDS|The way to the water")
b("Elephants even seem to call each other by something like a name. So somewhere out there, an old female may be calling one small calf, and only that calf will lift her head.","37425592@12,1.2,.55,.5 11760785@10,1.5,.5,.68",.6,fx="look:emerald")
b("One day there will be another great drought. That calf will be old by then. And everyone will be looking at her.","12596712@6,1.5,.6,.55 37219183@1.8,1.25,.52,.42",.6,fx="look:emerald")
b("If you had to lead your whole family to safety, from one memory you made as a child, could you find the way?","11434040@14,1.0,.5,.5;1 29171868@10,1.6,.5,.42;1.2",9.0,"END",fx="look:emerald")
# ---- PUBLISHING
THUMB=dict(full=True,hero=dict(i="40440639",t=5.6,crop=(1.5,.535,.72)),words=("1 IN 5","DIED"),hx=1250,hy=620,s1=300,s2=360,mw=760,split=.5,tint=(.92,1.05,1.2))
META=dict(open="1 in 5 will die",
 desc="In 1993 the rain stopped in Tarangire, Tanzania. In nine months, 16 of 81 elephant calves died. But most of the losses were in one clan. The families that walked away saved almost all of their babies, and scientists think the oldest elephants may have remembered the way.",
 facts=["Tarangire drought, calf deaths, clans and matriarch ages: Foley, Pettorelli & Foley, Biology Letters, 2008","Lions and elephant calves in drought: Loveridge et al., Journal of Zoology, 2006","Older matriarchs and lion roars: McComb et al., Proceedings of the Royal Society B, 2011","Recovery of a Tarangire elephant group: Foley & Faust, Oryx, 2010","Name-like calls: Pardo et al., Nature Ecology & Evolution, 2024","Savanna elephant decline: IUCN Red List, 2021","Elephant wells: Tsavo Trust. Calf weight, milk and weaning: SeaWorld animal guide"],
 tags=["baby elephant","elephant documentary","elephant calf","elephants","drought","matriarch elephant","elephant memory","Tarangire","animal documentary","wildlife documentary","emotional animal story","nature documentary","elephant family","do elephants never forget","RelateRipples"],
 pin="If you had to lead your family to safety from one childhood memory, could you do it? ❤️🐘")
