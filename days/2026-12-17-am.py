"""Day file 2026-12-17-am (Adam half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-17-am/credits.json)."""
import os
DAY = "2026-12-17-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

HAWAII = dict(
    photos={"iss": P("hi1"), "chain": P("hi2")},
    music=2, particles="bubbles",
    scenes=[
        dict(voice="Hawaii is moving toward Japan.", hl={"JAPAN"},
             bg="iss", cam=((0.76, 0.66, 0.8), (0.76, 0.7, 0.6)), fx=["glints"]),
        dict(voice="The islands ride on the Pacific Plate, which slowly drifts northwest.", hl={"NORTHWEST"},
             bg="chain", cam=((0.72, 0.6, 1.0), (0.4, 0.4, 1.0))),
        dict(voice="They creep about four inches closer every single year.", hl={"FOUR", "INCHES"},
             bg="chain", cam=((0.72, 0.62, 0.7), (0.72, 0.62, 0.5))),
        dict(voice="And Japan is still about thirty-nine hundred miles away.", hl={"THIRTY-NINE", "HUNDRED"},
             bg="ocean"),
        dict(voice="At that pace, the Big Island would reach Japan in sixty-three million years!", hl={"SIXTY-THREE", "MILLION"},
             bg="iss", cam=((0.4, 0.5, 1.0), (0.75, 0.68, 0.75)), fx=["glints"]),
    ])

BEAVER = dict(
    photos={"close": P("bv3"), "bank": P("bv1"), "swim": P("bv2")},
    music=0, particles="dust",
    scenes=[
        dict(voice="Beavers have iron in their teeth.", hl={"IRON"},
             bg="close", cam=((0.35, 0.45, 0.75), (0.3, 0.5, 0.55))),
        dict(voice="Iron in the enamel makes their orange front teeth extra tough.", hl={"TOUGH"},
             bg="close", cam=((0.3, 0.5, 0.55), (0.25, 0.55, 0.42))),
        dict(voice="That's how a beaver can gnaw straight through a whole tree.", hl={"TREE"},
             bg="bank", cam=((0.5, 0.6, 1.0), (0.55, 0.65, 0.7))),
        dict(voice="And those teeth never stop growing, for the beaver's whole life.", hl={"NEVER"},
             bg="swim", cam=((0.4, 0.5, 1.0), (0.35, 0.5, 0.7)), fx=["glints"]),
        dict(voice="Without chewing, their teeth would grow way too long!", hl={"LONG"},
             bg="close", cam=((0.5, 0.5, 1.0), (0.3, 0.5, 0.6))),
    ])

ISS = dict(
    photos={"rise": P("iss1"), "station": P("iss4"), "above": P("iss5"), "arm": P("iss2")},
    music=1, particles="stars", hook_text="Astronauts see 16 sunrises a day",
    scenes=[
        dict(voice="Astronauts can see 16 sunrises every day.", hl={"16"},
             bg="rise", cam=((0.48, 0.54, 0.7), (0.48, 0.54, 0.5)), fx=["glints"]),
        dict(voice="The space station circles the whole Earth about every ninety minutes.", hl={"NINETY"},
             bg="station", cam=((0.5, 0.7, 1.0), (0.5, 0.8, 0.65))),
        dict(voice="It races along at about 17,500 miles per hour.", hl={"17,500"},
             bg="above", cam=((0.3, 0.5, 1.0), (0.7, 0.5, 1.0))),
        dict(voice="So every orbit brings a brand new sunrise and sunset.", hl={"SUNRISE"},
             bg="arm", cam=((0.45, 0.5, 1.0), (0.5, 0.55, 0.75))),
        dict(voice="That adds up to over five thousand sunrises a year!", hl={"FIVE", "THOUSAND"},
             bg="rise", cam=((0.48, 0.54, 1.0), (0.48, 0.54, 0.7)), fx=["glints"]),
    ])

VANILLA = dict(
    photos={"pods": P("va2"), "green": P("va4"), "cured": P("va3")},
    music=3, particles="dust",
    scenes=[
        dict(voice="Vanilla comes from an orchid.", hl={"ORCHID"},
             bg="pods", cam=((0.45, 0.5, 0.75), (0.45, 0.55, 0.55))),
        dict(voice="Vanilla beans are actually the long seed pods of a climbing orchid vine.", hl={"SEED", "PODS"},
             bg="pods", cam=((0.4, 0.6, 0.55), (0.5, 0.45, 0.8))),
        dict(voice="But each vanilla flower stays open for only one day.", hl={"ONE", "DAY"},
             bg="pods", cam=((0.5, 0.3, 0.6), (0.5, 0.35, 0.45))),
        dict(voice="So farmers pollinate the flowers by hand, often with a toothpick.", hl={"HAND"},
             bg="green", cam=((0.82, 0.62, 0.7), (0.8, 0.62, 0.55))),
        dict(voice="Then the green pods are cured until they turn dark and fragrant!", hl={"DARK"},
             bg="cured", cam=((0.38, 0.65, 0.6), (0.33, 0.62, 0.48))),
    ])

RAIN = dict(
    photos={"drop": P("rd1"), "shaft": P("rd4"), "storm": P("rd5")},
    music=1, particles="bubbles", hook_text="Raindrops aren't shaped like teardrops",
    scenes=[
        dict(voice="Raindrops aren't shaped like teardrops.", hl={"TEARDROPS"},
             bg="drop", cam=((0.47, 0.42, 0.75), (0.47, 0.42, 0.55)), fx=["glints"]),
        dict(voice="The tiniest raindrops are almost perfectly round, like little marbles.", hl={"ROUND"},
             bg="drop", cam=((0.47, 0.42, 0.55), (0.47, 0.4, 0.4)), fx=["glints"]),
        dict(voice="Bigger drops get squashed by the air pushing up from below.", hl={"SQUASHED"},
             bg="shaft", cam=((0.6, 0.35, 0.8), (0.6, 0.45, 0.6))),
        dict(voice="So most falling raindrops are shaped more like hamburger buns!", hl={"HAMBURGER", "BUNS"},
             bg="storm", cam=((0.55, 0.4, 1.0), (0.7, 0.4, 0.8))),
        dict(voice="And if they grow too big, they burst into smaller drops.", hl={"BURST"},
             bg="shaft", cam=((0.4, 0.5, 1.0), (0.7, 0.45, 0.8)), fx=["glints"]),
    ])

VIDEOS = [
    dict(slug="hawaii", style="premium", spec=HAWAII,
         title="Hawaii Is Slowly Moving Toward Japan 🌋 #shorts",
         description="The Pacific Plate carries Hawaii about 4 inches northwest every year. 🌊 Where would you move your home if you could? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #hawaii #geology",
         sources=["https://www.usgs.gov/news/volcano-watch-big-island-japan-only-63-million-years",
                  "https://www.usgs.gov/faqs/how-fast-do-tectonic-plates-move"]),
    dict(slug="beaver", style="premium", spec=BEAVER,
         title="Beavers Have Iron in Their Teeth 🦫 #shorts",
         description="Iron-rich enamel keeps beaver teeth tough, and they never stop growing! 🌲 What animal fact surprised you most? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #beaver",
         sources=["https://www.mcgill.ca/oss/article/did-you-know/beavers-have-metal-teeth",
                  "https://nationalzoo.si.edu/animals/news/8-facts-celebrate-international-beaver-day"]),
    dict(slug="iss", style="premium", spec=ISS,
         title="Astronauts See 16 Sunrises Every Day 🌅 #shorts",
         description="The space station laps Earth every 90 minutes at about 17,500 mph. 🚀 Would you want to watch 16 sunrises a day? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #space #nasa",
         sources=["https://www.nasa.gov/image-article/star-trails-seen-from-low-earth-orbit/",
                  "https://www.nasa.gov/image-article/year-space-crew-will-see-10944-sunrises-sunsets/"]),
    dict(slug="vanilla", style="premium", spec=VANILLA,
         title="Vanilla Secretly Comes From an Orchid 🌸 #shorts",
         description="Each vanilla flower opens for just one day, so farmers pollinate them by hand! 🍦 What's your favorite vanilla treat? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #plants",
         sources=["https://uaex.uada.edu/yard-garden/resource-library/plant-week/vanilla-11-14-08.aspx",
                  "https://ask.ifas.ufl.edu/publication/HS1348",
                  "https://www.smithsonianmag.com/science-nature/bittersweet-story-vanilla-180962757/"]),
    dict(slug="rain", style="premium", spec=RAIN,
         title="Raindrops Aren't Shaped Like Teardrops 🌧️ #shorts",
         description="Falling raindrops actually look more like hamburger buns! 🍔 Did you picture teardrops too? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #weather #rain",
         sources=["https://www.usgs.gov/special-topic/water-science-school/science/are-raindrops-shaped-teardrops"]),
]
