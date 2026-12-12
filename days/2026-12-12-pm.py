"""Extra noon batch for 2026-12-12 (part A). Voice: am_adam."""
import os
DAY = "2026-12-12-pm"
VOICE = "am_adam"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")

POLAR = dict(
    photos={"pb1": P("pb1"), "pb2": P("pb2")},
    music=1, particles="snow",
    scenes=[
        dict(voice="Polar bears aren't actually white.", hl={"WHITE"},
             bg="pb2", cam=((0.55, 0.5, 1.0), (0.6, 0.62, 0.8)), fx=["glints"]),
        dict(voice="Under all that fur, their skin is jet black.", hl={"BLACK"},
             bg="pb2", cam=((0.6, 0.7, 0.75), (0.62, 0.8, 0.5))),
        dict(voice="Each hair is clear and hollow, with no color of its own.", hl={"CLEAR", "HOLLOW"},
             bg="pb2", cam=((0.68, 0.3, 0.7), (0.72, 0.27, 0.48))),
        dict(voice="The hairs scatter sunlight, so the whole coat looks white to us.", hl={"WHITE"},
             bg="pb1", cam=((0.37, 0.45, 1.0), (0.37, 0.38, 0.7)), fx=["glints"]),
        dict(voice="That dark skin helps soak up heat from the sun.", hl={"HEAT"},
             bg="pb1", cam=((0.85, 0.5, 0.9), (0.9, 0.45, 0.65)), fx=["glints"]),
        dict(voice="In zoos, algae can even grow inside those hollow hairs and turn bears green.", hl={"GREEN"},
             bg="pb2", cam=((0.6, 0.6, 0.6), (0.55, 0.5, 1.0))),
    ])

EAGLE = dict(
    photos={"eg1": P("eg1"), "eg2": P("eg2")},
    music=2, particles="dust",
    scenes=[
        dict(voice="This eagle nest weighed two tons.", hl={"TWO", "TONS"},
             bg="eg1", cam=((0.6, 0.5, 1.0), (0.6, 0.58, 0.78))),
        dict(voice="Bald eagles often reuse the same nest, adding new sticks every year.", hl={"EVERY"},
             bg="eg1", cam=((0.62, 0.62, 0.7), (0.56, 0.45, 0.45))),
        dict(voice="A typical nest is about four to six feet across.", hl={"SIX"},
             bg="eg2", cam=((0.45, 0.55, 1.0), (0.42, 0.6, 0.6))),
        dict(voice="But one nest in Florida grew about twenty feet deep.", hl={"TWENTY"},
             bg="eg1", cam=((0.62, 0.7, 0.55), (0.62, 0.5, 0.95))),
        dict(voice="It weighed almost two tons, about as much as a car.", hl={"CAR"},
             bg="eg2", cam=((0.42, 0.6, 0.55), (0.45, 0.5, 0.95))),
        dict(voice="It's one of the biggest bird nests ever recorded.", hl={"BIGGEST"},
             bg="eg1", cam=((0.53, 0.42, 0.5), (0.6, 0.55, 0.9))),
    ])

VIDEOS = [
    dict(slug="polar_bears", style="premium", spec=POLAR,
         title="Polar Bears Aren't Actually White 🐻‍❄️ #shorts",
         description="Their skin is black and every hair is clear and hollow! ❄️ Did you know this one? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #polarbear",
         sources=["https://education.nationalgeographic.org/resource/animals-101-polar-bears/",
                  "https://oceanconservancy.org/blog/2020/02/20/polar-bears-white-fur/"]),
    dict(slug="eagle_nest", style="premium", spec=EAGLE,
         title="This Eagle Nest Weighed Two Tons 🦅 #shorts",
         description="Bald eagles keep adding to the same nest year after year, and one in Florida reached almost two tons! 🪺 Have you ever seen an eagle nest? Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #birds #baldeagle",
         sources=["https://guinnessworldrecords.com/world-records/largest-birds-nest",
                  "https://myfwc.com/wildlifehabitats/profiles/birds/raptors-and-vultures/bald-eagle/"]),
]
