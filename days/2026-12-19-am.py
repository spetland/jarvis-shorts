"""Day file 2026-12-19-am (Adam half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-19-am/credits.json). Follow-ups of Dec 16 winners: "The Sun Is Actually White" (sun)
and "Camel Humps Don't Hold Water" (camel)."""
import os
DAY = "2026-12-19-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

BEAR = dict(
    photos={"tree": P("br1"), "family": P("br2")},
    music=2, particles="snow", hook_text="Bears skip the bathroom all winter",
    scenes=[
        dict(voice="Black bears can go up to 6 months without eating, drinking, or using the bathroom.",
             hl={"6", "MONTHS"}, bg="tree", cam=((0.5, 0.3, 0.7), (0.5, 0.3, 0.5))),
        dict(voice="They don't pee or poop the whole time they're in their winter dens.", hl={"DENS"},
             bg="family", cam=((0.33, 0.35, 0.6), (0.36, 0.33, 0.45))),
        dict(voice="Instead, their bodies recycle the waste, so it never builds up to toxic levels.", hl={"RECYCLE"},
             bg="family", cam=((0.45, 0.5, 0.8), (0.6, 0.55, 0.6))),
        dict(voice="And they burn stored fat for both food and water until spring!", hl={"FAT"},
             bg="tree", cam=((0.45, 0.5, 0.8), (0.48, 0.4, 0.6))),
    ])

SUN = dict(
    photos={"corona": P("su1"), "eclipse": P("su2"), "disk": P("su3")},
    music=1, particles="stars", hook_text="The Sun's outer layer is hotter",
    scenes=[
        dict(voice="You'd think it gets cooler away from the Sun. It gets 200 times hotter.", hl={"200", "HOTTER"},
             bg="corona", cam=((0.5, 0.5, 0.75), (0.5, 0.5, 0.55)), fx=["glints"]),
        dict(voice="The Sun's surface is about 10,000 degrees Fahrenheit.", hl={"10,000"},
             bg="disk", cam=((0.55, 0.45, 0.7), (0.58, 0.42, 0.5))),
        dict(voice="But its outer atmosphere, the corona, reaches millions of degrees.", hl={"MILLIONS"},
             bg="eclipse", cam=((0.52, 0.45, 0.6), (0.52, 0.45, 0.42))),
        dict(voice="Scientists still don't fully know why, so NASA sent a probe flying right through it!", hl={"PROBE"},
             bg="corona", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.7)), fx=["glints"]),
    ])

CAMEL = dict(
    photos={"eye": P("cm2"), "rest": P("cm4")},
    music=0, particles="dust", hook_text="Camels have three eyelids",
    scenes=[
        dict(voice="You blink with 2 eyelids. Camels have 3 to fight sandstorms.", hl={"3"},
             bg="eye", cam=((0.55, 0.5, 0.75), (0.62, 0.48, 0.5))),
        dict(voice="The third one works like a windshield wiper, sweeping sand out of the eye.", hl={"WIPER"},
             bg="eye", cam=((0.62, 0.48, 0.5), (0.64, 0.48, 0.35))),
        dict(voice="Double rows of long eyelashes block blowing sand too.", hl={"EYELASHES"},
             bg="rest", cam=((0.84, 0.38, 0.4), (0.86, 0.36, 0.3))),
        dict(voice="And camels can even seal their nostrils shut to keep sand out!", hl={"NOSTRILS"},
             bg="eye", cam=((0.3, 0.55, 0.6), (0.2, 0.55, 0.42))),
    ])

BIGBEN = dict(
    photos={"tower": P("bb1"), "close": P("bb2"), "bell": P("bb3")},
    music=3, particles="dust", hook_text="Big Ben isn't the tower",
    scenes=[
        dict(voice="You've called the wrong thing Big Ben your whole life. It's a 15-ton bell.", hl={"BELL"},
             bg="tower", cam=((0.33, 0.45, 0.8), (0.33, 0.4, 0.65))),
        dict(voice="The tower is the Elizabeth Tower, renamed in 2012.", hl={"ELIZABETH"},
             bg="close", cam=((0.42, 0.45, 0.9), (0.42, 0.33, 0.7))),
        dict(voice="Big Ben is the bell inside, and it cracked in 1859, months after first ringing.", hl={"CRACKED"},
             bg="bell", cam=((0.45, 0.4, 0.5), (0.45, 0.38, 0.4))),
        dict(voice="Engineers just turned it, and it still rings with that crack today!", hl={"CRACK"},
             bg="tower", cam=((0.33, 0.3, 0.55), (0.33, 0.25, 0.4))),
    ])

CHICK = dict(
    photos={"branch": P("ch2"), "seed": P("ch1"), "snow": P("ch3")},
    music=2, particles="snow", hook_text="Chickadees never forget a snack",
    scenes=[
        dict(voice="You lose your keys. Chickadees remember thousands of hiding spots.", hl={"THOUSANDS"},
             bg="branch", cam=((0.55, 0.6, 0.65), (0.55, 0.6, 0.45))),
        dict(voice="Every fall, these tiny birds stash seeds and insects all over the forest.", hl={"STASH"},
             bg="seed", cam=((0.6, 0.5, 0.75), (0.62, 0.48, 0.5))),
        dict(voice="Each time one hides food, its brain lights up a unique pattern, like a barcode.", hl={"BARCODE"},
             bg="snow", cam=((0.6, 0.6, 0.6), (0.68, 0.6, 0.4))),
        dict(voice="Later, that memory helps it find its food again to survive the winter!", hl={"WINTER"},
             bg="branch", cam=((0.5, 0.5, 0.9), (0.55, 0.6, 0.6))),
    ])

VIDEOS = [
    dict(slug="bear", style="premium", spec=BEAR,
         title="Black Bears Can Skip the Bathroom for 6 Months 🐻 #shorts",
         description="How black bears survive winter without going to the bathroom\nHibernating bears recycle their waste and burn fat for food and water. 🐻 Could you go a day without a snack? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #bears",
         sources=["https://www.nps.gov/katm/blogs/bear-hibernation.htm",
                  "https://www.nps.gov/articles/species-spotlight-black-bear.htm",
                  "https://www.nps.gov/articles/bears-winter.htm"]),
    dict(slug="corona", style="premium", spec=SUN,
         title="The Sun's Corona Is 200x Hotter Than Its Surface ☀️ #shorts",
         description="Why the Sun's corona is hotter than its surface\nThe surface is about 10,000°F, but the corona reaches millions of degrees, and NASA's Parker Solar Probe flies through it to find out why. ☀️ What would you ask the Sun? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #space #sun",
         sources=["https://svs.gsfc.nasa.gov/12903",
                  "https://www.nasa.gov/science-research/heliophysics/nasas-parker-solar-probe-and-the-curious-case-of-the-hot-corona",
                  "https://imagine.gsfc.nasa.gov/science/questions/corona.html"]),
    dict(slug="camel", style="premium", spec=CAMEL,
         title="Camels Have 3 Eyelids to Beat Sandstorms 🐪 #shorts",
         description="Why camels have three eyelids\nA third eyelid wipes sand away, double rows of lashes block it, and camels can close their nostrils. 🐪 Which desert animal should we cover next? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #camel",
         sources=["https://denverzoo.org/animals/bactrian-camel/",
                  "https://animals.sandiegozoo.org/animals/camel",
                  "https://www.nhm.ac.uk/discover/how-do-camels-survive-in-deserts.html"]),
    dict(slug="bigben", style="premium", spec=BIGBEN,
         title="Big Ben Has Been Cracked Since 1859 🔔 #shorts",
         description="Big Ben is the bell, not the tower\nThe tower is the Elizabeth Tower (renamed 2012); the Great Bell cracked in 1859 and still rings today. 🔔 Have you ever heard Big Ben? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #history #london",
         sources=["https://webtest.parliament.uk/about/living-heritage/building/palace/big-ben/facts-figures/great-bell",
                  "https://webtest.parliament.uk/globalassets/documents/commons-information-office/big-ben.pdf",
                  "https://www.history.com/news/how-did-big-ben-get-its-name"]),
    dict(slug="chickadee", style="premium", spec=CHICK,
         title="Chickadees Remember Thousands of Hiding Spots 🐦 #shorts",
         description="How chickadees remember where they hid food\nChickadees cache thousands of seeds each fall, and each hiding spot gets its own 'barcode' in the bird's brain. 🐦 Do chickadees visit your feeder? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #birds",
         sources=["https://www.smithsonianmag.com/smart-news/black-capped-chickadees-are-masters-of-memory-and-scientists-are-finding-out-why-180984064/",
                  "https://www.npr.org/2024/04/05/1198909635/chickadee-bird-brain-memory-brain-pattern-food"]),
]
