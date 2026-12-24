"""Dec 24 launch, remade with real clips (Pexels, ids in clips/2026-12-24-am/credits.json), instant hook, question ending.
Facts and sources are the ones verified in days/2026-12-22-am.py (robin) and days/2026-12-22-pm.py (cardinal, cheetah)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from examples.clip_template import SPEC as CHEETAH
DAY = "2026-12-24-am"
VOICE = "am_adam"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Follow for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
ROBIN = dict(
    clips={"front": C("ro3"), "snow": C("ro1"), "berry": C("ro2")}, music=2, hook_text="Robins don't all fly south.",
    scenes=[
        dict(voice="Robins don't all fly south.", hl={"DON'T"}, bg="front", at=17.5, cam=(0.56, 0.5, 1.0), drop=0.12),
        dict(voice="Lots of them stay put all winter, even in the snow.", hl={"SNOW"}, bg="snow", at=3.0, cam=(0.42, 0.3, 0.7)),
        dict(voice="When the ground freezes, they can't get worms, so they switch to berries.", hl={"BERRIES"}, bg="berry", at=5.0, cam=(0.32, 0.56, 0.7)),
        dict(voice="They gather in flocks and wander wherever the fruit is.", hl={"FLOCKS"}, bg="snow", at=13.5, cam=(0.43, 0.3, 0.6)),
        dict(voice="More birds means more eyes to spot danger, and to find the next berry tree!", hl={"EYES"}, bg="front", at=5.0, cam=(0.55, 0.5, 1.0), drop=0.12),
    ],
    question="Have you seen a robin this December?", question_hl={"DECEMBER"}, question_bg="front", question_at=17.5, question_cam=(0.56, 0.5, 1.0), question_drop=0.12)
CARDINAL = dict(
    clips={"she": C("ca2"), "he": C("ca3"), "fence": C("ca4")}, music=1, hook_text="Female cardinals break the rules.",
    scenes=[
        dict(voice="Female cardinals break the rules.", hl={"BREAK", "RULES"}, bg="she", at=1.0, cam=(0.39, 0.27, 0.55)),
        dict(voice="Most female songbirds in North America stay quiet. She sings, often from her nest.", hl={"SINGS"}, bg="fence", at=13.0, cam=(0.5, 0.42, 0.75)),
        dict(voice="Scientists think she's telling her mate whether to bring food.", hl={"FOOD"}, bg="he", at=2.0, cam=(0.47, 0.5, 0.8)),
        dict(voice="And cardinals don't migrate, so look for one in the snow this Christmas!", hl={"SNOW", "CHRISTMAS"}, bg="she", at=10.0, cam=(0.5, 0.45, 0.75)),
    ],
    question="Which is prettier, the red male or the golden female?", question_hl={"RED", "GOLDEN"}, question_bg="he", question_at=13.0, question_cam=(0.42, 0.56, 0.8))
VIDEOS = [
    dict(slug="robinwinter", spec=ROBIN, title="Robins Don't All Fly South for Winter 🐦 #shorts",
         description="Do robins migrate in winter? Not all of them\nMany American robins stay put or wander in winter flocks, trading worms for berries when the ground freezes. 🐦 Have you seen a robin this December?" + END,
         hashtags="#shorts #didyouknow #facts #birds #robin", sources=["https://blog.nature.org/2018/02/07/why-are-you-seeing-robins-in-winter/"]),
    dict(slug="cheetah", spec=CHEETAH, title="Cheetahs Can't Roar, They Chirp Like Birds 🐆 #shorts",
         description="What sound does a cheetah make?\nCheetahs can't roar: they chirp, purr, growl and hiss, and an intense chirp can be heard a mile away. 🐆 So is a cheetah a big cat or not?" + END,
         hashtags="#shorts #didyouknow #facts #animals #cheetah", sources=["https://nationalzoo.si.edu/node/10504"]),
    dict(slug="cardinal", spec=CARDINAL, title="Cardinals Break the Rule: Females Sing Too 🐦 #shorts",
         description="Do female cardinals sing? Yes\nOnly a few female North American songbirds sing, but female northern cardinals do, often from the nest, possibly to tell their mate when to bring food. 🐦 Which is prettier, the red male or the golden female?" + END,
         hashtags="#shorts #didyouknow #facts #birds #cardinal", sources=["https://allaboutbirds.org/guide/Northern_Cardinal/overview"]),
]
