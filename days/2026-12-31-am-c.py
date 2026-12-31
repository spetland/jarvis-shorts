"""Re-render: lies6 showed a rat as a mouse; the jaguar video had an unconfirmed cat and an upside-down shot."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-31-am.py"))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DAY = "2026-12-31-am-c"
VOICE = _m.VOICE
VIDEOS = [v for v in _m.VIDEOS if v["slug"] == "jaguar"]
