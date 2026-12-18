Vendored from https://github.com/Jakeschincariol/youtube-agent-skill (MIT, see LICENSE):
- hookscore.py + hooks.json (from skills/yt-script): scores a hook line on 5 properties and names its formula.
- title.py (from skills/yt-package): lints a title for mobile/desktop truncation, missing number, caps.
Both are dependency-free and offline. Usage:
  python3 -I tools/yt-agent/hookscore.py hooks.txt     # one candidate per line, ranked
  python3 -I tools/yt-agent/title.py titles.txt        # one title per line, ranked
