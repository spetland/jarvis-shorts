"""FILM=slug python3 post.py        -> up/youtube.json and up/details.txt: title, description with chapters and sources, tags, pinned comment"""
from core import *
M=FILM.META; C=open(f"{WK}/up/chapters.txt").read().strip(); D=f"{M['desc']}\n\n{M['pin'].split('?')[0]}? Tell me in the comments.\n\nCHAPTERS\n{C}\n\nSOURCES\n"+"\n".join("- "+f for f in M["facts"])+"\n\nFootage of many different animals, some filmed in parks and zoos. Clips from Pexels. The narration voice is computer generated.\n\nRelateRipples: real animals, real facts. Subscribe for a new story."
bad=[]
if len(FILM.TITLE)>70: bad.append(f"title {len(FILM.TITLE)} letters: 70 at most")
if len(D)>4900: bad.append("description too long")
if sum(len(t)+3 for t in M["tags"])>480: bad.append("too many tags")
if "—" in FILM.TITLE+D: bad.append("long dash")
json.dump(dict(title=FILM.TITLE,description=D,tags=M["tags"],pin=M["pin"]),open(f"{WK}/up/youtube.json","w"),indent=1,ensure_ascii=False); open(f"{WK}/up/details.txt","w").write(f"TITLE\n{FILM.TITLE}\n\nDESCRIPTION\n{D}\n\nTAGS\n{', '.join(M['tags'])}\n\nPIN THIS COMMENT\n{M['pin']}\n"); print(D); print("DETAILS OK" if not bad else "FIX: "+"; ".join(bad)); sys.exit(bool(bad))
