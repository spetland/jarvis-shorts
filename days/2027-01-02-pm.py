"""Jan 2, late run: gorillas sing while they eat, a hippo's closest relative is a whale."""
DAY = "2027-01-02-pm"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
GORILLA = dict(
    clips={k: C(k) for k in ("go1", "go3", "go4", "go5", "go6", "go7", "go8", "go9", "go10")}, music=2, hook_text="Gorillas sing while they eat.",
    scenes=[
        dict(voice="Gorillas sing while they eat.", hl={"GORILLAS", "SING"}, bg="go4", at=5.8, cam=(0.36, 0.1, 0.9)),
        dict(voice="Scientists recorded wild gorillas at dinner and heard two sounds.", hl={"WILD", "TWO"}, bg="go7", at=8.0, cam=(0.58, 0.45, 0.9),
             then=[dict(bg="go6", at=9.5, cam=(0.5, 0.5, 0.75))]),
        dict(voice="A long, low hum, and a string of random notes.", hl={"HUM", "NOTES"}, bg="go5", at=10.2, cam=(0.47, 0.5, 0.72),
             then=[dict(bg="go9", at=8.5, cam=(0.52, 0.35, 0.9))]),
        dict(voice="Silverbacks do it most, maybe to say: I'm still eating.", hl={"SILVERBACKS", "EATING"}, bg="go8", at=11.0, cam=(0.5, 0.0, 0.95),
             then=[dict(bg="go3", at=12.0, cam=(0.5, 0.5, 0.85))]),
        dict(voice="And they don't repeat one song. They seem to make up their own.", hl={"REPEAT", "OWN"}, bg="go10", at=5.0, cam=(0.45, 0.5, 0.9),
             then=[dict(bg="go5", at=0.5, cam=(0.45, 0.5, 1.0))]),
    ],
    question="Do you hum when the food is good?", question_hl={"HUM", "FOOD"}, question_bg="go1", question_at=6.0, question_cam=(0.42, 0.5, 1.0))
HIPPO = dict(
    clips={k: C(k) for k in ("hi1", "hi2", "hi6", "hi7", "hi9", "wh1", "wh5")}, music=0, hook_text="Hippos' closest relatives are whales.",
    scenes=[
        dict(voice="Hippos' closest relatives are whales.", hl={"HIPPOS", "HIPPOS'", "WHALES"}, bg="hi9", at=8.5, cam=(0.505, 0.5, 1.0)),
        dict(voice="Scientists used to think it was pigs.", hl={"PIGS"}, bg="hi2", at=3.5, cam=(0.6, 0.5, 0.8)),
        dict(voice="Then DNA pointed them to the ocean.", hl={"DNA", "OCEAN"}, bg="wh1", at=6.0, cam=(0.5, 0.5, 1.0)),
        dict(voice="The ancestor they share lived about 55 million years ago.", hl={"55", "MILLION"}, bg="hi7", at=2.0, cam=(0.69, 0.5, 1.0),
             then=[dict(bg="wh5", at=6.0, cam=(0.5, 0.35, 0.8))]),
        dict(voice="And the first whales had four legs, and walked on land.", hl={"FOUR", "LEGS", "LAND"}, bg="wh1", at=0.3, cam=(0.5, 0.5, 1.0),
             then=[dict(bg="hi6", at=12.5, cam=(0.5, 0.5, 0.75))]),
    ],
    question="So is a hippo a land whale, or is a whale a sea hippo?", question_hl={"LAND", "SEA"}, question_bg="hi1", question_at=3.6, question_cam=(0.5, 0.5, 1.0))
VIDEOS = [
    dict(slug="gorillasong", spec=GORILLA, title="Gorillas Sing While They Eat, and Make It Up 🦍 #shorts",
         description="Do gorillas really sing when they eat?\nResearchers recorded two groups of wild western lowland gorillas in the Republic of Congo and heard steady low hums and short made-up melodies at mealtimes, mostly from adult males. It may tell the group that dinner isn't over yet. 🦍 Do you hum when the food is good?" + END,
         hashtags="#shorts #didyouknow #facts #animals #gorilla", sources=["https://sciencedaily.com/releases/2016/02/160224145549.htm", "https://congo.wcs.org/Newsroom/ID/25044/Adult-Male-Gorillas-Call-More-During-Feeding-Than-Females-Juveniles", "https://www.scientificamerican.com/article/gorillas-hum-and-sing-while-they-eat-to-say-do-not-disturb/", "https://www.mentalfloss.com/animals/gorillas-hum-happy-tunes-while-they-eat-new-research-finds"]),
    dict(slug="hippowhale", spec=HIPPO, title="Hippos' Closest Living Relatives Are Whales 🦛 #shorts",
         description="What animal is most closely related to a hippo?\nNot the pig, as scientists long thought. DNA points to whales: they and hippos share an ancestor from about 55 million years ago, and the earliest whales were four-legged animals that walked on land. 🐋 So is a hippo a land whale, or is a whale a sea hippo?" + END,
         hashtags="#shorts #didyouknow #facts #animals #hippo", sources=["https://www.amnh.org/explore/news-blogs/research-posts/whale-hippo-aquatic-skin", "https://science.psu.edu/news/gene-study-shows-whales-are-kin-hippos", "https://www.amnh.org/explore/news-blogs/ambulocetus-walking-whale", "https://www.cbsnews.com/news/study-hippos-whales-related"]),
]
