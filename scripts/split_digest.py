"""Découpe un numéro du Digest (markdown) en fichiers d'articles.

Usage : python3 split_digest.py <numero.md> <dossier_articles>
"""
import json
import pathlib
import re
import sys
import pathlib

RUBRIQUES = [
    ("Actualité", "actualite"),
    ("Physique du quotidien", "physique"),
    ("Sciences", "sciences"),
    ("Tech", "tech-ia"),
    ("Histoire de France", "feuilleton-france"),
    ("Histoire du Brésil", "feuilleton-bresil"),
    ("Histoire", "ca-s-est-passe"),
    ("Culture", "culture"),
    ("Jeu de société", "jeux-societe"),
    ("Jeu vidéo", "jeux-video"),
    ("Littérature", "sf"),
    ("Le dossier", "dossier"),
]

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
RE_DATE = re.compile(r"(\d{1,2})(?:er)? (" + "|".join(MOIS) + r")(?: (-?\d{1,4}))?")
RE_NE = re.compile(r"^(Née?) un (\d{1,2})(?:er)? (" + "|".join(MOIS) + r")|, née? un (\d{1,2})", re.I)


TAGS_EXTRA = json.loads((pathlib.Path(__file__).parent / "tags-digest.json").read_text(encoding="utf-8"))


def periode(annee):
    """Tag d'époque à partir d'une année (négative avant J.-C.)."""
    a = int(annee)
    if a < 476:
        return "histoire/antiquite"
    if a < 1453:
        return "histoire/moyen-age"
    if a < 1600:
        return "histoire/renaissance"
    if a < 1789:
        return "histoire/epoque-moderne"
    if a < 1815:
        return "histoire/revolution-empire"
    if a < 1914:
        return "histoire/xixe"
    if a < 2000:
        return "histoire/xxe"
    return "histoire/contemporain"


def tags_themes(tag, title, date, eph):
    t = []
    if eph and eph[1]:
        t.append(periode(eph[1]))
    if tag.startswith("feuilleton"):
        t.append("histoire/france" if tag == "feuilleton-france" else "histoire/bresil")
        m = re.match(r"Épisode \d+ · (?:vers |environ )?(-?\d{1,4})", title)
        if m:
            t.append(periode(m.group(1)))
    if tag == "physique":
        t += TAGS_EXTRA["physique"].get(date, [])
    if tag == "sf":
        t += TAGS_EXTRA["sf"].get(date, [])
    if tag == "jeux-societe":
        for cle, v in TAGS_EXTRA["jeux-societe"].items():
            if title.startswith(cle) or title.startswith("Les " + cle):
                t += v
    out = []
    for x in t:
        if x not in out:
            out.append(x)
    return out


def ephemeride(tag, title, body, date):
    """Renvoie (jour 'MM-JJ', année ou None) pour un article daté, sinon None."""
    if tag == "ca-s-est-passe":
        m = RE_DATE.search(title)
        if m:
            jour = f"{MOIS.index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}"
            annee = m.group(3)
            if annee and re.search(re.escape(m.group(0)) + r"\s+(avant notre ère|av\. J\.-C\.)", title):
                annee = "-" + annee
            return jour, annee
        return date[5:], None
    if tag == "culture" and RE_DATE.match(title):
        m = RE_DATE.match(title)
        return f"{MOIS.index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}", m.group(3)
    if tag == "culture" and re.search(r"\bnée? un\b", title, re.I):
        m = RE_DATE.search(title)
        jour = f"{MOIS.index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}" if m else date[5:]
        y = re.search(r"(?:naît|née?)[^.]{0,40}?(années )?\b(1\d{3}|20\d{2})\b", body)
        ok = y and "années" not in body[max(0, y.start(2) - 8):y.start(2)]
        return jour, (y.group(2) if ok else None)
    return None


def tag_for(h2):
    for key, tag in RUBRIQUES:
        if key in h2:
            return tag
    raise SystemExit(f"Rubrique inconnue : {h2}")


def clean_title(t):
    t = t.replace("*", "").strip()
    return t


def file_name(date, title):
    name = re.sub(r'[:/\\?"<>|#&]', "", title)
    name = re.sub(r"\s+", " ", name).strip()
    return f"{date} - {name}.md"


def main():
    src = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    text = src.read_text(encoding="utf-8")
    date = re.search(r"^date: (\S+)", text, re.M).group(1)
    body = text.split("\n---\n", 2)[-1] if text.startswith("---") else text
    # sections ## ...
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    written = []
    for sec in sections:
        h2, rest = sec.split("\n", 1)
        rest = re.split(r"^---\s*$", rest, flags=re.M)[0].strip("\n")
        tag = tag_for(h2)
        if tag == "dossier":
            title = clean_title(h2.split("—", 1)[1])
            articles = [(title, rest)]
        else:
            parts = re.split(r"^### ", rest, flags=re.M)[1:]
            articles = []
            for p in parts:
                t, b = p.split("\n", 1)
                articles.append((clean_title(t), b.strip("\n")))
        for title, b in articles:
            eph = ephemeride(tag, title, b, date)
            tags = [tag] if not (eph and tag == "culture") else [tag, "ca-s-est-passe"]
            extra = ""
            if eph:
                extra += f'jour: "{eph[0]}"\n'
                if eph[1]:
                    extra += f'annee: "{eph[1]}"\n'
            if tag.startswith("feuilleton"):
                m = re.match(r"Épisode (\d+)", title)
                if m:
                    extra += f"episode: {m.group(1)}\n"
            fm = (
                "---\n"
                f'title: "{title.replace(chr(34), chr(39))}"\n'
                f"date: {date}\n"
                "tags:\n"
                + "".join(f"  - digest/{t}\n" for t in tags)
                + "".join(f"  - {t}\n" for t in tags_themes(tag, title, date, eph))
                + extra
                + f'numero: "[[Le Digest/{date}]]"\n'
                "---\n\n"
            )
            path = out / file_name(date, title)
            path.write_text(fm + b.strip() + "\n", encoding="utf-8")
            written.append((tag, path.name))
    for tag, n in written:
        print(f"{tag:10} {n}")
    print(len(written), "articles")


if __name__ == "__main__":
    main()
