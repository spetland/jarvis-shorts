"""Day file 2026-12-22-am (Adam half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-22-am/credits.json). Follow-ups of Dec 20 winners: "Snow Leopards Can't Roar" (snow leopard tail)
and "Red Doesn't Make Bulls Angry" (cow stomach). Holiday/winter tie-ins: robins in winter, pine cones."""
import os
DAY = "2026-12-22-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

SNOWTAIL = dict(
    photos={"stand": P("sl2"), "step": P("sl1"), "yawn": P("sl4"), "sit": P("sl3")},
    music=0, particles="snow", hook_text="Snow leopards grow their own scarf",
    scenes=[
        dict(voice="You own a scarf. A snow leopard grows its own, about three feet long.", hl={"SCARF"},
             bg="sit", cam=((0.38, 0.5, 0.9), (0.38, 0.5, 0.7))),
        dict(voice="That thick, fluffy tail can be almost as long as the rest of its body.", hl={"TAIL"},
             bg="stand", cam=((0.74, 0.45, 0.8), (0.8, 0.47, 0.65))),
        dict(voice="When it's freezing, the cat curls up and wraps it around its body and face.", hl={"WRAPS"},
             bg="yawn", cam=((0.42, 0.55, 0.8), (0.4, 0.52, 0.6))),
        dict(voice="And on steep, rocky cliffs, that same tail helps it keep its balance!", hl={"BALANCE"},
             bg="step", cam=((0.32, 0.4, 0.85), (0.34, 0.42, 0.75))),
    ])

ROBIN = dict(
    photos={"snow": P("ro3"), "berry": P("ro4"), "ground": P("ro1")},
    music=2, particles="snow", hook_text="Robins don't all fly south",
    scenes=[
        dict(voice="You were taught robins fly south for winter. Lots of them never leave.", hl={"NEVER"},
             bg="snow", cam=((0.5, 0.42, 0.65), (0.5, 0.42, 0.5))),
        dict(voice="When the ground freezes, they can't get worms, so they switch to berries.", hl={"BERRIES"},
             bg="berry", cam=((0.45, 0.42, 0.75), (0.45, 0.4, 0.55))),
        dict(voice="They gather in flocks and wander wherever the fruit is.", hl={"FLOCKS"},
             bg="ground", cam=((0.42, 0.45, 0.75), (0.4, 0.5, 0.5))),
        dict(voice="More birds means more eyes to spot danger, and to find the next berry tree!", hl={"EYES"},
             bg="snow", cam=((0.45, 0.42, 0.5), (0.52, 0.42, 0.7))),
    ])

PINE = dict(
    photos={"big": P("pi3"), "forest": P("pi2"), "hand": P("pi1")},
    music=3, particles="snow", hook_text="Dead pine cones can still move",
    scenes=[
        dict(voice="A 120,000 year old pine cone got wet, and it still moved.", hl={"120,000", "MOVED"},
             bg="big", cam=((0.5, 0.42, 0.95), (0.5, 0.4, 0.8))),
        dict(voice="Its cells are long dead. The scales just soak up water and bend shut.", hl={"WATER"},
             bg="forest", cam=((0.5, 0.5, 0.7), (0.52, 0.52, 0.5))),
        dict(voice="When they dry out, they open again, so the wind can carry the seeds far.", hl={"OPEN"},
             bg="big", cam=((0.5, 0.35, 0.7), (0.5, 0.3, 0.55))),
        dict(voice="So even the dead pine cone on your Christmas wreath can still open and close!", hl={"CHRISTMAS"},
             bg="hand", cam=((0.48, 0.5, 0.55), (0.49, 0.5, 0.4))),
    ])

TIGER = dict(
    photos={"face": P("ti4"), "stare": P("ti3"), "lying": P("ti2"), "close": P("ti1")},
    music=1, particles="dust", hook_text="Tigers have striped skin too",
    scenes=[
        dict(voice="If you shaved a tiger, you'd still see its stripes. They're on its skin.", hl={"SKIN"},
             bg="face", cam=((0.55, 0.45, 0.95), (0.54, 0.45, 0.8))),
        dict(voice="Vets see it when they trim a patch of fur to treat one.", hl={"VETS"},
             bg="stare", cam=((0.42, 0.5, 0.95), (0.43, 0.48, 0.8))),
        dict(voice="A zebra's stripes are only in its coat. Underneath, its skin is black.", hl={"ZEBRA'S"},
             bg="lying", cam=((0.5, 0.45, 0.95), (0.68, 0.45, 0.9))),
        dict(voice="And no two tigers match, so scientists can tell them apart by their stripes!", hl={"STRIPES"},
             bg="close", cam=((0.55, 0.5, 0.95), (0.54, 0.45, 0.8))),
    ])

COW = dict(
    photos={"field": P("co1"), "close": P("co2"), "barn": P("co4")},
    music=2, particles="dust", hook_text="Cows don't have 4 stomachs",
    scenes=[
        dict(voice="You were taught cows have four stomachs. They really have just one.", hl={"STOMACHS", "ONE."},
             bg="field", cam=((0.62, 0.45, 1.0), (0.63, 0.45, 0.92))),
        dict(voice="It's split into four rooms, and each one does a different job.", hl={"FOUR"},
             bg="field", cam=((0.38, 0.45, 0.8), (0.5, 0.45, 0.8))),
        dict(voice="The biggest, called the rumen, can hold 25 gallons or more.", hl={"25", "RUMEN"},
             bg="close", cam=((0.32, 0.45, 1.0), (0.34, 0.42, 0.9))),
        dict(voice="Tiny microbes in there break down tough grass that your stomach never could!", hl={"MICROBES"},
             bg="barn", cam=((0.22, 0.4, 0.9), (0.2, 0.35, 0.7))),
    ])

VIDEOS = [
    dict(slug="snowtail", style="premium", spec=SNOWTAIL,
         title="Snow Leopards Wear Their 3-Foot Tail Like a Scarf 🐆 #shorts",
         description="Why snow leopards have such long tails\nA snow leopard's thick tail is about 3 feet long: it wraps around the cat like a scarf in the cold and helps it balance on cliffs. 🐆 Would you want a built-in scarf? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #snowleopard",
         sources=["https://snowleopard.org/snow-leopard-facts/physical-features/",
                  "https://animaldiversity.org/accounts/Uncia_uncia",
                  "https://kids.nationalgeographic.com/animals/mammals/facts/snow-leopard"]),
    dict(slug="robinwinter", style="premium", spec=ROBIN,
         title="Robins Don't All Fly South for Winter 🐦 #shorts",
         description="Do robins migrate in winter? Not all of them\nMany American robins stay put or wander in winter flocks, trading worms for berries when the ground freezes. 🐦 Have you seen a robin this December? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #birds #robin",
         sources=["https://blog.nature.org/2018/02/07/why-are-you-seeing-robins-in-winter/"]),
    dict(slug="pinecone", style="premium", spec=PINE,
         title="A 120,000-Year-Old Pine Cone Can Still Move 🌲 #shorts",
         description="Why pine cones open and close\nPine cone scales are dead tissue that bends shut when wet and opens when dry; scientists saw it even in a fossil cone about 120,000 years old. 🌲 Is there a pine cone in your Christmas decorations? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #nature #pinecone",
         sources=["https://www.nature.com/articles/srep40302",
                  "https://www.bio.uni-freiburg.de/news/20170111-speck-en",
                  "https://www.nature.com/articles/37745.pdf",
                  "https://www.bio.uni-freiburg.de/news/20220531-speck-en"]),
    dict(slug="cowstomach", style="premium", spec=COW,
         title="Cows Don't Actually Have 4 Stomachs 🐄 #shorts",
         description="How many stomachs does a cow have? Just one\nA cow has one stomach with four compartments; the biggest, the rumen, can hold 25 gallons or more and is full of microbes that break down grass. 🐄 Were you taught four stomachs too? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #cow",
         sources=["https://ansci.wsu.edu/2022/08/02/myth-cattle-have-four-stomachs/",
                  "https://extension.umn.edu/dairy-nutrition/ruminant-digestive-system",
                  "https://extension.msstate.edu/publications/understanding-the-ruminant-animal-digestive-system"]),
    dict(slug="tigerskin", style="premium", spec=TIGER,
         title="Tigers Have Striped Skin, Not Just Striped Fur 🐅 #shorts",
         description="Do tigers have striped skin? Yes\nA tiger's stripes show on its skin as well as its fur, and every tiger's pattern is unique, which is how scientists tell them apart. 🐅 Which big cat is your favorite? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #tiger",
         sources=["https://www.nationalgeographic.com/news/2017/03/animals-skin-colors-zebras-big-cats/",
                  "https://theconversation.com/why-do-tigers-have-stripes-145223"]),
]
