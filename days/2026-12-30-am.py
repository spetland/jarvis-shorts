"""Dec 30: lynx ear tufts are a mystery, 3 Animal Lies #5, giraffe tongues are purple."""
DAY = "2026-12-30-am"
VOICE = "bm_george"
C = lambda n: f"clips/{DAY}/{n}.mp4"
END = " Subscribe for a new fact every day!\nPresented by Northbound Sites: https://northboundsites.netlify.app"
LYNX = dict(
    clips={k: C(k) for k in ("ly2", "ly6", "ly8", "ly9", "ly11")}, music=1, sponsor_pos="left", hook_text="Nobody knows why lynx have ear tufts.",
    scenes=[
        dict(voice="Nobody knows why lynx have ear tufts.", hl={"NOBODY", "TUFTS"}, bg="ly11", at=9.0, cam=(0.52, 0.5, 1.0), drop=0.08),
        dict(voice="One idea: they catch sound, like tiny antennas.", hl={"SOUND", "ANTENNAS"}, bg="ly9", at=9.6, cam=(0.6, 0.5, 1.0), drop=0.08),
        dict(voice="Another: they help lynx send signals.", hl={"SIGNALS"}, bg="ly11", at=1.0, cam=(0.40, 0.5, 1.0), drop=0.08),
        dict(voice="But we do know those big furry paws work like snowshoes.", hl={"PAWS", "SNOWSHOES"}, bg="ly6", at=2.5, cam=(0.38, 0.55, 0.7),
             then=[dict(bg="ly2", at=6.0, cam=(0.5, 0.55, 0.7))]),
        dict(voice="And those eyes can spot a mouse 250 feet away.", hl={"EYES", "MOUSE", "250"}, bg="ly8", at=5.0, cam=(0.42, 0.5, 1.0), drop=0.07),
    ],
    question="So what do you think the tufts are for?", question_hl={"YOU", "TUFTS"}, question_bg="ly9", question_at=5.0, question_cam=(0.54, 0.5, 1.0), question_drop=0.07)
LIES = dict(
    clips={k: C(k) for k in ("ra1", "ra4", "tu3", "tu4", "tu5", "ea2", "hk1")}, music=2, hook_text="Three animal lies you still believe.",
    scenes=[
        dict(voice="Three animal lies you still believe.", hl={"LIES"}, bg="ra1", at=7.7, cam=(0.43, 0.5, 1.0), drop=0.08),
        dict(voice="Lie one: raccoons wash their food. Water makes their paws more sensitive, so they're really feeling it.", hl={"RACCOONS", "PAWS", "FEELING"},
             bg="ra4", at=8.5, cam=(0.5, 0.5, 1.0), then=[dict(bg="ra4", at=11.8, cam=(0.53, 0.5, 1.0))]),
        dict(voice="Lie two: turtles can crawl out of their shells. The shell is made from their own ribs and backbone.", hl={"SHELLS", "RIBS", "BACKBONE"},
             bg="tu5", at=8.0, cam=(0.4, 0.5, 1.0), then=[dict(bg="tu4", at=2.0, cam=(0.5, 0.5, 1.0))]),
        dict(voice="Lie three: bald eagles scream like in the movies.", hl={"EAGLES", "SCREAM"}, bg="ea2", at=1.0, cam=(0.5, 0.5, 1.0)),
        dict(voice="That's usually a red-tailed hawk. Real eagles whistle and chirp.", hl={"HAWK", "CHIRP"}, bg="hk1", at=8.4, cam=(0.45, 0.45, 0.75),
             then=[dict(bg="ea2", at=10.6, cam=(0.5, 0.5, 1.0))]),
    ],
    question="Which movie gets animals the most wrong?", question_hl={"MOVIE", "WRONG"}, question_bg="tu5", question_at=11.5, question_cam=(0.4, 0.5, 1.0))
GIRAFFE = dict(
    clips={k: C(k) for k in ("gi1", "gi7", "gi8", "gi11", "gj2", "gj5")}, music=3, sponsor_pos="right", hook_text="A giraffe's tongue is purple.",
    scenes=[
        dict(voice="A giraffe's tongue is purple.", hl={"PURPLE"}, bg="gi1", at=6.8, cam=(0.5, 0.5, 1.0)),
        dict(voice="It's about 18 inches long, and it grabs leaves almost like a hand.", hl={"18", "INCHES", "HAND"}, bg="gj2", at=3.7, cam=(0.55, 0.55, 0.9), then=[dict(bg="gi7", at=12.5, cam=(0.45, 0.45, 0.85))]),
        dict(voice="But why purple? The best guess is built-in sunscreen.", hl={"PURPLE", "SUNSCREEN"}, bg="gj5", at=1.0, cam=(0.63, 0.5, 1.0)),
        dict(voice="Giraffes eat for hours with their tongues out in the sun.", hl={"HOURS", "SUN"}, bg="gi8", at=9.0, cam=(0.38, 0.5, 1.0)),
        dict(voice="And the part that stays inside its mouth? Still pink.", hl={"INSIDE", "PINK"}, bg="gi11", at=5.0, cam=(0.52, 0.5, 1.0)),
    ],
    question="Could you touch your nose with your tongue?", question_hl={"NOSE", "TONGUE"}, question_bg="gi1", question_at=8.5, question_cam=(0.5, 0.5, 1.0))
VIDEOS = [
    dict(slug="lynx", spec=LYNX, title="Nobody Knows Why Lynx Have Ear Tufts 🐾 #shorts",
         description="Why do lynx have tufts on their ears?\nScientists still aren't sure: the tufts may help with hearing or with sending signals. Their furry paws work like snowshoes, and they can spot a mouse 250 feet away. 🐾 So what do you think the tufts are for?" + END,
         hashtags="#shorts #didyouknow #facts #animals #lynx", sources=["https://www.smithsonianmag.com/videos/smn-carpathianpredators-101-clip01-eurasianlyn", "https://www.nationalgeographic.com/animals/mammals/facts/lynx", "https://felidaefund.org/learn/cats/eurasian-lynx", "https://bristolzoo.org.uk/news/7-surprising-facts-about-lynx"]),
    dict(slug="lies5", spec=LIES, title="3 Animal Lies You Still Believe (Raccoons, Eagles) 🦝 #shorts",
         description="Do raccoons wash their food? Can turtles leave their shells? Do bald eagles scream?\nWetting a raccoon's paws makes them more sensitive, a turtle's shell includes its ribs and backbone, and the movie eagle scream is usually a red-tailed hawk. 🦝 Which movie gets animals the most wrong?" + END,
         hashtags="#shorts #didyouknow #facts #animals #raccoon", sources=["https://pubs.ext.vt.edu/CNRE/cnre-148/cnre-148.html", "https://northernwoodlands.org/outside_story/article/raccoons-hands", "https://www.nationalgeographic.com/science/article/how-the-turtle-got-its-shell-through-skeletal-shifts-and-muscular-origami", "https://www.nhpr.org/2025-07-03/bald-eagle-sound-hollywood-red-tailed-hawk", "https://mdc.mo.gov/blogs/discover-nature-notes/hollywoods-voice-choice-0"]),
    dict(slug="giraffetongue", spec=GIRAFFE, title="Why a Giraffe's Tongue Is Purple 🦒 #shorts",
         description="Why do giraffes have purple tongues?\nThe leading theory is sun protection: dark pigment covers the front of the 18-inch tongue, while the base that stays in the mouth is pink. 🦒 Could you touch your nose with your tongue?" + END,
         hashtags="#shorts #didyouknow #facts #animals #giraffe", sources=["https://askdruniverse.wsu.edu/2026/02/05/why-are-giraffes-tongues-purple/", "https://giraffeconservation.org/facts-about-giraffe/how-long-is-a-giraffes-tongue-what-color-is-it/", "https://www.thestar.com.my/news/true-or-not/2026/08/19/quickcheck-is-it-true-that-a-giraffe039s-tongue-is-purple"]),
]
