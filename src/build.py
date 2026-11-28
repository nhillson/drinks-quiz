import json
cards = json.load(open("src/cards.json"))
slim = [{k: c[k] for k in ("id","name","cat","sec","note","say")} for c in cards]
t = open("src/template.html").read().replace("/*CARDS*/[]", json.dumps(slim))
open("index.html","w").write(t); print(len(t)//1024, "KB")
# Photos live in img/<id>.jpg, listed in img/photos.json (edit them from photos.html).
