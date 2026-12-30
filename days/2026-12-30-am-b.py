"""Re-render of 3 Animal Lies #5: the first version cut off the hawk's head."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-30-am.py"))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DAY = "2026-12-30-am-b"
VOICE = _m.VOICE
VIDEOS = [v for v in _m.VIDEOS if v["slug"] == "lies5"]
