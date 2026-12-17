UNSAFE_SIGNS = [
    "spark", "smoke", "burning", "burnt", "burning smell",
    "odour", "odor", "weird smell", "strange smell",
    "shock", "electrocut", "tingl", "melted", "sizzl", "short circuit",
    "exposed wire", "bare wire",
    "tripping", "trips the mcb", "keeps tripping", "mcb trips",
    "smell of gas", "gas smell", "smell gas", "smells of gas",
    "water near the plug", "near the plug", "wet plug", "wet socket",
    "water inside", "leaking onto",
]

TECHNICIAN_ONLY = [
    "gas geyser", "lpg", "cylinder", "gas heater", "pilot light",
]


def check_safety(text):
    t = text.lower()

    unsafe = [w for w in UNSAFE_SIGNS if w in t]
    if unsafe:
        return {"level": "unsafe", "matched": unsafe}

    tech = [w for w in TECHNICIAN_ONLY if w in t]
    if tech:
        return {"level": "technician_only", "matched": tech}

    return {"level": "ok", "matched": []}