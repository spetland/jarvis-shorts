"""Day file 2026-12-19-pm (af_heart half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-19-pm/credits.json). Earth/geography/weather and food skipped through Dec 21 (growth loop)."""
import os
DAY = "2026-12-19-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

MACHU = dict(
    photos={"peak": P("mp1"), "old": P("mp2")},
    music=3, particles="dust", hook_text="Machu Picchu has zero mortar",
    scenes=[
        dict(voice="Machu Picchu has no mortar at all, yet it's stood through 500 years of earthquakes.",
             hl={"NO", "MORTAR"}, bg="peak", cam=((0.4, 0.55, 0.8), (0.4, 0.6, 0.62))),
        dict(voice="The Inca cut stones so precisely a knife blade won't fit between them.",
             hl={"KNIFE"}, bg="peak", cam=((0.3, 0.8, 0.5), (0.36, 0.78, 0.38))),
        dict(voice="And it sits right on top of two fault lines.", hl={"FAULT"},
             bg="old", cam=((0.45, 0.55, 0.9), (0.5, 0.55, 0.7))),
        dict(voice="In quakes, the stones are said to bounce, then settle back into place!", hl={"BOUNCE"},
             bg="peak", cam=((0.42, 0.25, 0.6), (0.42, 0.3, 0.8))),
    ])

ALUM = dict(
    photos={"mall": P("wm1"), "tip": P("wm2"), "apex": P("wm4")},
    music=1, particles="dust", hook_text="Aluminum once cost as much as silver",
    scenes=[
        dict(voice="You've got aluminum foil at home. In 1884 it was worth as much as silver.",
             hl={"SILVER"}, bg="apex", cam=((0.5, 0.45, 0.85), (0.5, 0.42, 0.65))),
        dict(voice="So the Washington Monument got an aluminum tip.",
             hl={"ALUMINUM"}, bg="mall", cam=((0.38, 0.32, 0.45), (0.38, 0.3, 0.32))),
        dict(voice="At 100 ounces, it was the largest aluminum casting of its time.", hl={"100"},
             bg="tip", cam=((0.48, 0.45, 1.0), (0.48, 0.4, 0.85))),
        dict(voice="Two years later, a new process made aluminum cheap!", hl={"CHEAP"},
             bg="apex", cam=((0.5, 0.5, 1.0), (0.5, 0.45, 0.75))),
    ])

NEUTRON = dict(
    photos={"star": P("ns1"), "crab": P("ns2")},
    music=0, particles="stars", hook_text="A sugar cube weighing a mountain",
    scenes=[
        dict(voice="One sugar cube of neutron star weighs as much as a mountain, 1 billion tons.",
             hl={"BILLION", "TONS"}, bg="star", cam=((0.4, 0.4, 0.7), (0.4, 0.38, 0.5)), fx=["glints"]),
        dict(voice="It's what's left when a giant star explodes and its core collapses.",
             hl={"COLLAPSES"}, bg="crab", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.75)), fx=["glints"]),
        dict(voice="It crams more mass than the Sun into a city-sized ball.", hl={"CITY"},
             bg="crab", cam=((0.5, 0.5, 0.6), (0.52, 0.5, 0.45))),
        dict(voice="NASA says it's the densest matter we can directly observe!", hl={"DENSEST"},
             bg="star", cam=((0.45, 0.45, 1.0), (0.4, 0.4, 0.7)), fx=["glints"]),
    ])

EUROPA = dict(
    photos={"moon": P("eu1"), "ice": P("eu2")},
    music=2, particles="stars", hook_text="This moon may hold more water",
    scenes=[
        dict(voice="Jupiter's moon Europa may hold twice as much water as all of Earth's oceans.",
             hl={"TWICE"}, bg="moon", cam=((0.5, 0.3, 1.0), (0.5, 0.32, 0.85)), fx=["glints"]),
        dict(voice="It's hidden under ice, and those red streaks are cracks in it.",
             hl={"ICE"}, bg="ice", cam=((0.5, 0.5, 0.9), (0.55, 0.5, 0.65))),
        dict(voice="The salty ocean below could be 40 to 100 miles deep.", hl={"100", "MILES"},
             bg="moon", cam=((0.4, 0.25, 0.5), (0.6, 0.25, 0.5))),
        dict(voice="NASA's Europa Clipper is on its way there now, arriving in 2030!", hl={"2030"},
             bg="ice", cam=((0.45, 0.45, 0.6), (0.4, 0.5, 0.85))),
    ])

REINDEER = dict(
    photos={"bull": P("rd1"), "group": P("rd2"), "walk": P("rd3"), "herd": P("rd4")},
    music=1, particles="snow", hook_text="Santa's reindeer are probably girls",
    scenes=[
        dict(voice="You've pictured Santa's reindeer as boys. The antlers say they're probably female.",
             hl={"FEMALE"}, bg="walk", cam=((0.62, 0.45, 0.8), (0.66, 0.42, 0.62))),
        dict(voice="Reindeer are the only deer where both males and females grow antlers.", hl={"BOTH"},
             bg="group", cam=((0.6, 0.5, 0.9), (0.62, 0.55, 0.7))),
        dict(voice="Males drop theirs in late fall, after mating season.", hl={"DROP"},
             bg="bull", cam=((0.38, 0.45, 0.8), (0.4, 0.45, 0.6))),
        dict(voice="Females keep theirs all winter, so antlers at Christmas likely mean a girl!",
             hl={"CHRISTMAS"}, bg="herd", cam=((0.55, 0.6, 1.0), (0.6, 0.62, 0.75)), fx=["glints"]),
    ])

VIDEOS = [
    dict(slug="machu", style="premium", spec=MACHU,
         title="Machu Picchu Was Built With Zero Mortar 🏔️ #shorts",
         description="How Machu Picchu was built without mortar\nThe Inca fitted every stone so tightly a knife blade won't slip between them, right on top of two fault lines. 🏔️ Would you hike up to see it? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #history #machupicchu",
         sources=["https://www.nationalgeographic.com/travel/article/machu-picchu-secrets",
                  "https://www.history.com/articles/machu-picchu-construction",
                  "https://www.scientificamerican.com/article/inca-stonemasonry/",
                  "https://www.smithsonianmag.com/smart-news/machu-picchu-was-purposely-built-top-intersecting-fault-lines-180973216/"]),
    dict(slug="aluminum", style="premium", spec=ALUM,
         title="In 1884, Aluminum Was Worth as Much as Silver 🏛️ #shorts",
         description="Why the Washington Monument has an aluminum tip\nIn 1884 aluminum cost about as much as silver, so the monument was capped with a 100-ounce aluminum pyramid. 🏛️ What everyday thing do you think was once a luxury? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #history #science",
         sources=["https://www.nps.gov/articles/000/wamocap.htm",
                  "https://www.archives.gov/publications/prologue/2014/summer/aluminum-tip-monument",
                  "https://www.mentalfloss.com/geography/national-parks/whats-point-pyramid-atop-washington-monument",
                  "https://www.acs.org/education/whatischemistry/landmarks/aluminumprocess.html"]),
    dict(slug="neutron", style="premium", spec=NEUTRON,
         title="A Neutron Star Sugar Cube Weighs 1 Billion Tons ⭐ #shorts",
         description="How heavy is a neutron star?\nA sugar cube of neutron star material would weigh about 1 billion tons on Earth, about as much as a mountain. ⭐ What space fact blows your mind most? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #space #neutronstar",
         sources=["https://imagine.gsfc.nasa.gov/science/objects/pulsars1.html",
                  "https://science.nasa.gov/universe/stories/quick-reads/neutron-stars-are-weird/",
                  "https://www.sciencenews.org/article/neutron-star-stuff-just-neutrons-no-quarks",
                  "https://svs.gsfc.nasa.gov/20267"]),
    dict(slug="europa", style="premium", spec=EUROPA,
         title="Europa May Hold 2x More Water Than Earth's Oceans 🌊 #shorts",
         description="Jupiter's moon Europa may have twice Earth's ocean water\nA salty ocean 40 to 100 miles deep may hide under Europa's ice, and NASA's Europa Clipper arrives in 2030. 🌊 Do you think life could live there? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #space #europa",
         sources=["https://science.nasa.gov/jupiter/jupiter-moons/europa/europa-facts/",
                  "https://science.nasa.gov/mission/europa-clipper/why-europa-evidence-for-an-ocean/",
                  "https://europa.nasa.gov/in-depth"]),
    dict(slug="reindeer", style="premium", spec=REINDEER,
         title="Santa's Reindeer Are Probably All Female 🦌 #shorts",
         description="Why Santa's reindeer are probably female\nBoth male and female reindeer grow antlers, but males drop theirs in late fall while females keep them through winter. 🦌 Which reindeer is your favorite? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #reindeer",
         sources=["https://www.pbs.org/wnet/nature/blog/reindeer-fact-sheet",
                  "https://www.pbs.org/newshour/science/7-things-didnt-know-reindeer",
                  "https://www.discoverwildlife.com/animal-facts/mammals/why-do-female-reindeer-grow-antlers/"]),
]
