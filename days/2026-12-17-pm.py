"""Day file 2026-12-17-pm (af_heart half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-17-pm/credits.json)."""
import os
DAY = "2026-12-17-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

SLOTH = dict(
    photos={"green": P("sl1"), "hang": P("sl2"), "face": P("sl3")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Sloths grow algae in their fur.", hl={"ALGAE"},
             bg="green", cam=((0.6, 0.55, 0.7), (0.62, 0.55, 0.5))),
        dict(voice="Each hair has tiny grooves where green algae can grow.", hl={"GROOVES"},
             bg="face", cam=((0.55, 0.45, 0.8), (0.5, 0.55, 0.5))),
        dict(voice="The green tint helps them hide among the rainforest leaves.", hl={"HIDE"},
             bg="green", cam=((0.4, 0.5, 1.0), (0.6, 0.55, 0.85))),
        dict(voice="Their fur is also home to moths, beetles and other tiny critters.", hl={"MOTHS"},
             bg="hang", cam=((0.55, 0.5, 0.9), (0.6, 0.5, 0.65))),
        dict(voice="Scientists think sloths may even snack on the algae!", hl={"SNACK"},
             bg="face", cam=((0.55, 0.4, 0.75), (0.55, 0.38, 0.5))),
    ])

SUN = dict(
    photos={"disk": P("su1"), "fire": P("su2")},
    music=2, particles="stars", hook_text="The Sun outweighs all the planets",
    scenes=[
        dict(voice="The Sun outweighs all the planets combined.", hl={"OUTWEIGHS"},
             bg="fire", cam=((0.5, 0.5, 0.8), (0.5, 0.5, 0.6)), fx=["glints"]),
        dict(voice="It holds about 99.8 percent of all the mass in our solar system.", hl={"99.8"},
             bg="disk", cam=((0.22, 0.5, 1.0), (0.78, 0.5, 1.0))),
        dict(voice="Every planet, moon and asteroid shares the tiny bit left over.", hl={"TINY"},
             bg="space"),
        dict(voice="And most of that leftover is just one planet, giant Jupiter.", hl={"JUPITER"},
             bg="space"),
        dict(voice="Over a million Earths could fit inside the Sun!", hl={"MILLION"},
             bg="fire", cam=((0.6, 0.4, 0.7), (0.4, 0.6, 0.6)), fx=["glints"]),
    ])

CASHEW = dict(
    photos={"apple": P("ca1"), "bunch": P("ca3")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Cashews grow outside their fruit.", hl={"OUTSIDE"},
             bg="apple", cam=((0.45, 0.55, 0.8), (0.45, 0.6, 0.6))),
        dict(voice="Each cashew hangs from the bottom of a juicy cashew apple.", hl={"APPLE"},
             bg="apple", cam=((0.45, 0.4, 0.6), (0.45, 0.72, 0.5))),
        dict(voice="And every cashew apple grows just one single nut.", hl={"ONE"},
             bg="bunch", cam=((0.3, 0.5, 1.0), (0.55, 0.55, 0.7))),
        dict(voice="Its shell holds an oil related to itchy poison ivy.", hl={"POISON", "IVY"},
             bg="apple", cam=((0.45, 0.75, 0.6), (0.45, 0.75, 0.42))),
        dict(voice="So cashews are always shelled and heated before they reach the store!", hl={"SHELLED"},
             bg="bunch", cam=((0.55, 0.55, 0.65), (0.5, 0.5, 0.95))),
    ])

LAKE = dict(
    photos={"calm": P("ls1"), "shore": P("ls2"), "sunset": P("ls3")},
    music=2, particles="bubbles", hook_text="This lake could flood two continents",
    scenes=[
        dict(voice="Lake Superior could flood two continents.", hl={"CONTINENTS"},
             bg="shore", cam=((0.6, 0.5, 0.8), (0.65, 0.5, 0.6)), fx=["glints"]),
        dict(voice="It holds about ten percent of Earth's surface fresh water.", hl={"TEN", "PERCENT"},
             bg="calm", cam=((0.3, 0.55, 0.9), (0.7, 0.55, 0.9)), fx=["glints"]),
        dict(voice="Spread out, it would cover North and South America a foot deep.", hl={"FOOT"},
             bg="ocean"),
        dict(voice="It's the biggest freshwater lake on Earth by surface area.", hl={"BIGGEST"},
             bg="shore", cam=((0.5, 0.5, 1.0), (0.7, 0.35, 0.7))),
        dict(voice="And at its deepest, it plunges over thirteen hundred feet!", hl={"THIRTEEN", "HUNDRED"},
             bg="sunset", cam=((0.5, 0.4, 0.9), (0.5, 0.6, 0.6)), fx=["glints"]),
    ])

FLYTRAP = dict(
    photos={"bed": P("ft2"), "trap": P("ft3")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Venus flytraps can count.", hl={"COUNT"},
             bg="trap", cam=((0.5, 0.35, 0.7), (0.55, 0.3, 0.5))),
        dict(voice="One touch on a trigger hair isn't enough to close the trap.", hl={"ONE"},
             bg="trap", cam=((0.6, 0.25, 0.5), (0.6, 0.3, 0.38))),
        dict(voice="A second touch within about twenty seconds snaps it shut.", hl={"SECOND"},
             bg="bed", cam=((0.6, 0.5, 0.75), (0.62, 0.45, 0.5))),
        dict(voice="That stops raindrops and falling leaves from fooling it.", hl={"RAINDROPS"},
             bg="bed", cam=((0.4, 0.5, 1.0), (0.7, 0.5, 0.8))),
        dict(voice="After five touches, it starts making juices to digest its bug!", hl={"FIVE"},
             bg="trap", cam=((0.5, 0.5, 1.0), (0.5, 0.35, 0.6))),
    ])

VIDEOS = [
    dict(slug="sloth", style="premium", spec=SLOTH,
         title="Sloths Grow Algae in Their Fur 🦥 #shorts",
         description="Tiny grooves in sloth hair let green algae grow, helping them hide in the trees! 🌿 What's the slowest animal you've seen? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #sloth",
         sources=["https://www.nationalzoo.si.edu/node/11358",
                  "https://www.smithsonianmag.com/science-nature/what-drives-a-sloths-ritualistic-trek-to-poop-180949419/",
                  "https://news.mongabay.com/2014/03/sloths-moths-and-algae-a-surprising-partnership-sheds-light-on-a-mystery/"]),
    dict(slug="sun", style="premium", spec=SUN,
         title="The Sun Outweighs All the Planets ☀️ #shorts",
         description="The Sun holds about 99.8% of all the mass in our solar system! 🪐 Which planet would you visit first? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #sun",
         sources=["https://www.nasa.gov/solar-system/its-surprisingly-hard-to-go-to-the-sun/",
                  "https://starchild.gsfc.nasa.gov/docs/StarChild/solar_system_level2/solar_system.html"]),
    dict(slug="cashew", style="premium", spec=CASHEW,
         title="Cashews Grow Outside Their Fruit 🥜 #shorts",
         description="Every cashew hangs from the bottom of a cashew apple, one nut per fruit! 🍎 Did you know cashews looked like this? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #plants",
         sources=["https://www.livescience.com/46602-where-do-cashews-come-from.html",
                  "https://www.ipm.org/amomentofscience/why-cashews-arent-sold-in-the-shell/"]),
    dict(slug="superior", style="premium", spec=LAKE,
         title="This Lake Could Flood Two Continents 🌊 #shorts",
         description="Lake Superior holds about 10% of Earth's surface fresh water! 💧 Have you ever seen a Great Lake? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #geography #lakesuperior",
         sources=["https://www.nps.gov/piro/learn/nature/lake-superior.htm",
                  "https://www.seagrant.wisc.edu/resources/the-formation-of-the-great-lakes/lake-superior/",
                  "https://livescience.com/31952-lake-superior.html"]),
    dict(slug="flytrap", style="premium", spec=FLYTRAP,
         title="Venus Flytraps Can Actually Count 🪴 #shorts",
         description="A flytrap only snaps shut after two touches, and starts digesting after five! 🪰 Would you keep one as a pet plant? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #plants #science",
         sources=["https://www.snexplores.org/article/eating-venus-flytraps-must-count",
                  "https://bionumbers.hms.harvard.edu/bionumber.aspx?id=113537"]),
]
