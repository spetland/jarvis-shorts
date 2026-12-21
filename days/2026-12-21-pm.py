"""Day file 2026-12-21-pm (af_heart half of the 8:00-9:00 AM launch). Premium style, real public-domain/CC0 photos
(see photos/2026-12-21-pm/credits.json). 5 animal facts (Dec 21 = 8/10 animals). Holiday tie-in: reindeer = caribou
(reindeer was a Dec 19 top video). Earth/geography and food still skipped through Dec 21."""
import os
DAY = "2026-12-21-pm"
VOICE = "af_heart"
P = lambda name: os.path.join("photos", DAY, name + ".jpg")
SPONSOR = "Presented by Northbound Sites: https://northboundsites.netlify.app"

CARIBOU = dict(
    photos={"bull": P("cb3"), "walk": P("cb1"), "herd": P("cb2")},
    music=1, particles="snow", hook_text="Reindeer and caribou are the same animal",
    scenes=[
        dict(voice="Santa's reindeer and wild caribou are the exact same animal.", hl={"SAME"},
             bg="bull", cam=((0.45, 0.5, 1.0), (0.42, 0.48, 0.8))),
        dict(voice="They're one species, with one scientific name: Rangifer tarandus.", hl={"SPECIES"},
             bg="walk", cam=((0.66, 0.45, 1.0), (0.72, 0.42, 0.8))),
        dict(voice="In North America, it's called caribou. In Europe and Asia, it's reindeer.", hl={"CARIBOU", "REINDEER"},
             bg="herd", cam=((0.5, 0.3, 0.9), (0.55, 0.45, 0.75))),
        dict(voice="The difference? All caribou are wild, but many reindeer are herded!", hl={"WILD", "HERDED"},
             bg="bull", cam=((0.6, 0.45, 1.0), (0.4, 0.45, 1.0))),
    ])

WOLF = dict(
    photos={"howl": P("wf5"), "face": P("wf3"), "rock": P("wf1")},
    music=3, particles="snow", hook_text="Wolves don't howl at the moon",
    scenes=[
        dict(voice="You were taught wolves howl at the moon. Scientists found no link at all.", hl={"MOON"},
             bg="howl", cam=((0.76, 0.4, 0.8), (0.78, 0.35, 0.62))),
        dict(voice="Wolves don't howl more on a full moon than on any other night.", hl={"FULL"},
             bg="face", cam=((0.45, 0.3, 0.8), (0.42, 0.28, 0.6))),
        dict(voice="They howl to call their pack together and warn rival wolves away.", hl={"PACK"},
             bg="rock", cam=((0.42, 0.4, 1.0), (0.42, 0.35, 0.8)), fx=["glints"]),
        dict(voice="They point their noses up so the howl carries for miles, not to see the moon!", hl={"MILES"},
             bg="howl", cam=((0.8, 0.3, 0.6), (0.84, 0.2, 0.45))),
    ])

DOLPHIN = dict(
    photos={"leap": P("dl3")},
    music=0, particles="bubbles", hook_text="Dolphins sleep with half a brain",
    scenes=[
        dict(voice="Your brain sleeps all at once. A dolphin's sleeps one half at a time.", hl={"HALF"},
             bg="leap", cam=((0.6, 0.55, 0.8), (0.62, 0.58, 0.62)), fx=["glints"]),
        dict(voice="One side of its brain rests, while the other side stays wide awake.", hl={"AWAKE"},
             bg="leap", cam=((0.45, 0.45, 1.0), (0.5, 0.5, 0.85)), fx=["glints"]),
        dict(voice="The eye linked to the awake side stays open, watching for predators.", hl={"OPEN"},
             bg="leap", cam=((0.72, 0.6, 0.5), (0.75, 0.62, 0.35))),
        dict(voice="And that awake half reminds it to swim up to the surface and breathe!", hl={"BREATHE"},
             bg="ocean", cam=((0.5, 0.5, 1.0), (0.5, 0.5, 0.8))),
    ])

WALRUS = dict(
    photos={"head": P("wr1"), "ice": P("wr2"), "herd": P("wr3")},
    music=2, particles="snow", hook_text="Walruses walk on their teeth",
    scenes=[
        dict(voice="Walruses walk on their teeth. Their name literally means tooth walker.", hl={"TEETH"},
             bg="head", cam=((0.42, 0.5, 0.75), (0.4, 0.5, 0.58))),
        dict(voice="Those huge tusks are really two extra long canine teeth.", hl={"CANINE"},
             bg="head", cam=((0.42, 0.62, 0.6), (0.42, 0.66, 0.45))),
        dict(voice="Walruses hook them into the ice to haul their heavy bodies out of the water.", hl={"ICE"},
             bg="ice", cam=((0.5, 0.5, 0.8), (0.55, 0.5, 0.6)), fx=["glints"]),
        dict(voice="They also use them to open breathing holes and fight off predators!", hl={"HOLES"},
             bg="herd", cam=((0.4, 0.5, 0.8), (0.6, 0.5, 0.8))),
    ])

ARMADILLO = dict(
    photos={"walk": P("ar2"), "grass": P("ar3")},
    music=1, particles="dust", hook_text="Armadillos always have identical quadruplets",
    scenes=[
        dict(voice="Nine-banded armadillos always have four identical babies.", hl={"FOUR", "IDENTICAL"},
             bg="walk", cam=((0.6, 0.55, 1.0), (0.65, 0.55, 0.8))),
        dict(voice="The mother makes just one egg, and it splits into four embryos.", hl={"ONE"},
             bg="grass", cam=((0.42, 0.65, 0.9), (0.4, 0.68, 0.75))),
        dict(voice="So every litter is four brothers or four sisters, sharing one placenta.", hl={"BROTHERS", "SISTERS"},
             bg="walk", cam=((0.45, 0.6, 1.0), (0.6, 0.55, 0.85))),
        dict(voice="Scientists have studied these quadruplets for over a century!", hl={"CENTURY"},
             bg="grass", cam=((0.5, 0.6, 1.0), (0.42, 0.65, 0.85))),
    ])

VIDEOS = [
    dict(slug="caribou", style="premium", spec=CARIBOU,
         title="Reindeer and Caribou Are the Same Animal 🦌 #shorts",
         description="Are reindeer and caribou the same animal? Yes\nReindeer and caribou are one species, Rangifer tarandus: caribou in North America, reindeer in Europe and Asia; all caribou are wild, while many reindeer are herded. 🦌 Did you know they were the same? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #reindeer",
         sources=["https://www.nps.gov/articles/000/reinderrvscaribou.htm",
                  "https://uaf.edu/news/archives/news-archives-2002-2010/featured/04/reindeer/difference.php",
                  "https://www.nationalgeographic.com/animals/mammals/facts/caribou"]),
    dict(slug="wolfmoon", style="premium", spec=WOLF,
         title="Wolves Don't Actually Howl at the Moon 🐺 #shorts",
         description="Do wolves howl at the moon? No\nWolves howl no more on full-moon nights; they howl to gather their pack and warn off rivals, and point their noses up so the sound carries for miles. 🐺 Have you ever heard a wolf howl? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #wolves",
         sources=["https://www.nps.gov/articles/why-wolves-howl.htm",
                  "https://nationalzoo.si.edu/node/10397",
                  "https://livescience.com/animals/why-do-wolves-howl",
                  "https://www.mentalfloss.com/animals/are-wolves-really-howling-moon"]),
    dict(slug="dolphinsleep", style="premium", spec=DOLPHIN,
         title="Dolphins Sleep With Half Their Brain Awake 🐬 #shorts",
         description="How dolphins sleep with half their brain\nDolphins rest one brain hemisphere at a time; the eye on the awake side stays open for predators and the awake half keeps them surfacing to breathe. 🐬 Which animal's sleep habits surprise you most? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #dolphins",
         sources=["https://www.smithsonianmag.com/smart-news/dolphins-sleep-with-only-half-their-brain-at-a-time-81426439/",
                  "https://scientificamerican.com/article/meet-the-animals-that-literally-sleep-with-one-eye-open",
                  "https://utmsi.utexas.edu/science-and-the-sea/radio-program/sleeping-dolphins/",
                  "https://pmc.ncbi.nlm.nih.gov/articles/PMC8742503"]),
    dict(slug="walrus", style="premium", spec=WALRUS,
         title="Walruses Walk on Their Teeth 🦭 #shorts",
         description="Why walruses are called tooth walkers\nOdobenus means \"tooth walker\": walrus tusks are long canine teeth they hook into ice to haul out, open breathing holes and fend off predators. 🦭 What would you name the walrus? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #walrus",
         sources=["https://www.adfg.alaska.gov/index.cfm?adfg=walrus.main",
                  "https://amnh.org/exhibitions/permanent/ocean-life/walrus",
                  "https://www.pbs.org/wnet/nature/blog/walrus-fact-sheet"]),
    dict(slug="armadillo", style="premium", spec=ARMADILLO,
         title="Armadillos Have 4 Identical Babies Every Time 🐾 #shorts",
         description="Why armadillos always have identical quadruplets\nA nine-banded armadillo's single fertilized egg splits into four embryos sharing one placenta, so every litter is four identical same-sex babies. 🐾 Would you have guessed that? Follow for a new fact every day!\n\n" + SPONSOR,
         hashtags="#shorts #didyouknow #facts #animals #armadillo",
         sources=["https://www.amnh.org/exhibitions/permanent/north-american-mammals/nine-banded-armadillo",
                  "https://carnegiemnh.org/armadillo-identical-quadruplets-every-time/",
                  "https://ui.adsabs.harvard.edu/abs/1998AmSci..86..274L/abstract",
                  "https://www.sciencenews.org/article/50-years-ago-armadillos-hinted-dna-wasnt-destiny"]),
]
