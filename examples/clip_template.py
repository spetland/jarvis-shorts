"""The format since Dec 24: real clips, instant hook, sponsor lower, question ending. Run from the repo root:
python3 examples/clip_template.py OUT.mp4  (needs clips/cheetah-test, see fetch_clips.py; Pexels ids in its credits.json)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine_v2
C = lambda n: f"clips/cheetah-test/{n}.mp4"
SPEC = dict(
    clips={"face": C("c5"), "walk": C("c4"), "wild": C("c3"), "cubs": C("c6"), "side": C("c2")},
    music=3, hook_text="Cheetahs can't roar. They chirp.",
    scenes=[
        dict(voice="Cheetahs can't roar. They chirp.", hl={"CHIRP"}, bg="face", at=15.5, cam=(0.48, 0.5, 1.0)),
        dict(voice="Yes, the fastest land animal on Earth sounds like a little bird.", hl={"BIRD"}, bg="walk", at=3.0, cam=(0.66, 0.5, 1.0)),
        dict(voice="Lions and tigers can roar, but a cheetah's throat isn't built for it.", hl={"THROAT"}, bg="side", at=13.5, cam=(0.44, 0.45, 0.9), drop=0.05),
        dict(voice="Females chirp to attract mates, and a loud chirp can carry a whole mile.", hl={"MILE"}, bg="wild", at=12.5, cam=(0.36, 0.62, 0.7)),
        dict(voice="And when a cheetah relaxes, it purrs, just like a house cat!", hl={"PURRS"}, bg="cubs", at=2.5, cam=(0.42, 0.5, 1.0)),
    ],
    question="So is a cheetah a big cat or not?", question_hl={"BIG", "CAT"}, question_bg="face", question_at=18.4, question_cam=(0.48, 0.5, 1.0))
if __name__ == "__main__":
    print("DUR", engine_v2.render(SPEC, sys.argv[1], "out/work_clip_template", voice="bm_george"))
