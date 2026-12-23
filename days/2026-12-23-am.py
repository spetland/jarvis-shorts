"""Day file 2026-12-23-am (Adam half). Only 1 new video: Buffer capped the channel at 3 posts/day, and 4 finished
Dec 22 Adam videos were still unposted. Follow-up of "Walruses Walk on Their Teeth" (Dec 21's top video)."""
import os
DAY = "2026-12-23-am"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

WALRUS = dict(
    photos={"head": P("wr1"), "herd": P("wr3"), "ice": P("wr4")},
    music=1, particles="bubbles", hook_text="That's not a mustache",
    scenes=[
        dict(voice="You think that's a mustache. It's up to 700 whiskers that hunt for clams.", hl={"MUSTACHE", "700", "WHISKERS"},
             bg="head", cam=((0.44, 0.5, 0.75), (0.45, 0.46, 0.6))),
        dict(voice="Walruses feed on the Arctic seafloor, where it's too murky to see much.", hl={"MURKY"},
             bg="ice", cam=((0.5, 0.5, 0.9), (0.5, 0.5, 0.75))),
        dict(voice="So they sweep those stiff whiskers along the bottom and feel for buried shells.", hl={"FEEL"},
             bg="head", cam=((0.45, 0.42, 0.55), (0.45, 0.4, 0.42))),
        dict(voice="Then they suck the clam right out, and can finish six in a minute!", hl={"SIX"},
             bg="herd", cam=((0.4, 0.5, 0.8), (0.55, 0.5, 0.8))),
    ])

VIDEOS = [
    dict(slug="walruswhiskers", style="premium", spec=WALRUS,
         title="Walruses Find Dinner With Up to 700 Whiskers 🦭 #shorts",
         description="Why walruses have whiskers\nA walrus has about 400 to 700 stiff whiskers, the most of any seal, sea lion or walrus, and uses them to feel for clams on the dark seafloor. 🦭 Did you think it was a mustache? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #walrus",
         sources=["https://www.guinnessworldrecords.com/world-records/596662-most-whiskers-on-a-pinniped",
                  "https://seaworld.org/animals/facts/mammals/walrus/",
                  "https://fisherybulletin.nmfs.noaa.gov/sites/default/files/pdf-content/1983/813/oliver.pdf",
                  "https://www.pbs.org/wnet/nature/blog/walrus-fact-sheet"]),
]
