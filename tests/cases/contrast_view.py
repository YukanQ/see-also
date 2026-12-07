# Test case: Score contrast view (score_contrast.py) from the search page.
# Run: python3 contrast_view.py <project folder> [output file]  (or via pytest, see tests/README.md)
import sys, os, types, json, subprocess, tempfile, shutil, re, random
src = os.path.realpath(sys.argv[1]); sys.modules["fitz"] = types.ModuleType("fitz")
T = tempfile.mkdtemp(); [shutil.copy(os.path.join(src, f), T) for f in ["app.py","indexer.py","embedder.py","score_contrast.py","speicher.py", "ocr.py"]]
shutil.copytree(os.path.join(src,"templates"), T+"/templates")
json.dump({"pdf_base_dir": T}, open(T+"/config.json","w")); sys.path.insert(0, T); os.chdir(T)
import app as A
res=[]
def check(n, ok, d=""): res.append(bool(ok)); print("ok    " if ok else "FEHLER", n, d)
c = A.app.test_client()
check("ohne Suche: Meldung", c.post("/scores/bars").status_code == 400)
_rng = random.Random(1)   # 0.4.1: vorher je Wert ein neuer Generator -> lauter gleiche Werte, kein "normal"
for name, sc in [("normal", sorted((_rng.gauss(0.78, 0.03) for _ in range(9104)), reverse=True)), ("flach", [0.5]*50)]:
    A.LAST_SEARCH_ALL_SCORES = list(sc)
    r = c.post("/scores/bars").get_json()
    json.dump(sc, open("/tmp/k.json","w"))
    subprocess.run([sys.executable, "score_contrast.py", "/tmp/k.json", "--out", "/tmp/k.html", "--no-open"], capture_output=True)
    alt = open("/tmp/k.html").read()
    # 0.4.1: der Server haengt einen Link zur Hilfe an, das Werkzeug nicht
    strip = lambda h: re.sub(r' <a href="[^"]*" target="_blank" rel="noopener">How is this computed\?</a>', "",
                             re.sub(r"<title>.*?</title>", "", h))
    if name == "normal":
        check("normal: Link zur Erklaerung in der Hilfe", 'href="/help#contrast"' in r["html"])
        check("normal: Zahl der Dokumente mit Tausenderpunkt", "of 9,104 documents" in r["html"])
        check("normal: Streuung per MAD geschaetzt", "(MAD)" in r["html"] and "1.4826 × MAD" in r["html"])
    check(f"{name}: Inhalt wie bisher als Unterprozess", r["ok"] and strip(r["html"]) == strip(alt).replace("k.json", "letzte Suche"), "" )
# 0.4.1: Hilfeseite
h = c.get("/help")
t = h.get_data(as_text=True)
check("Hilfe: Seite erreichbar", h.status_code == 200)
check("Hilfe: Kontrastrechnung mit Beispiel erklaert", 'id="contrast"' in t and "MAD = median( |score − m| )" in t
      and "σ̂ = 1.4826 × MAD" in t and "z = (score − m) / σ̂" in t and "Why 3?" in t
      and "help_contrast.png" in t)
check("Hilfe: Beispielrechnung stimmt", all(f"<td>{z}</td>" in t for z in ("12.8", "1.3", "0.0"))
      and abs((0.860 - 0.7570) / 0.0210 - 4.9) < 0.05 and abs((0.823 - 0.7570) / 0.0210 - 3.1) < 0.05)
check("Kopfzeile: Link zur Hilfe auf der Suchseite", 'href="/help"' in c.get("/").get_data(as_text=True))
print(f"ERGEBNIS: {sum(res)}/{len(res)}"); sys.exit(0 if all(res) else 1)
