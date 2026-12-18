import os, sys
sys.path.insert(0, "/home/user/jarvis-shorts"); os.chdir("/home/user/jarvis-shorts")
import engine_v2
P = lambda n: os.path.join("photos", "2026-12-12-x1", n + ".jpg")
spec = dict(photos={"o1": P("ow1"), "o2": P("ow2")}, music=1, particles="dust",
    hook_text="Owls can't move their eyes.",
    scenes=[
        dict(voice="Owls can't move their eyes. Not even a little.", hl={"EYES"}, bg="o1", cam=((0.36, 0.56, 0.66), (0.35, 0.53, 0.46))),
        dict(voice="They aren't round like ours. They're long tubes, locked inside the skull.", hl={"TUBES", "LOCKED"}, bg="o1", cam=((0.35, 0.53, 0.44), (0.35, 0.51, 0.35))),
        dict(voice="So an owl twists its whole head instead, up to two hundred seventy degrees.", hl={"HEAD", "SEVENTY"}, bg="o2", cam=((0.45, 0.42, 0.95), (0.45, 0.4, 0.62))),
        dict(voice="And its brain never runs out of blood, thanks to extra room around its neck arteries.", hl={"BLOOD", "ARTERIES"}, bg="o1", cam=((0.36, 0.66, 0.72), (0.35, 0.57, 0.52))),
    ])
d = engine_v2.render(spec, "/tmp/claude-0/s/738573685210/scratchpad/v2/owls_v2.mp4", "/tmp/claude-0/s/738573685210/scratchpad/v2/work", voice="am_adam")
print("DUR", d)
