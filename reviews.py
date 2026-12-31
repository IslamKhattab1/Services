# -*- coding: utf-8 -*-
"""Reviews loaded from the Portfolio's own review file (data/reviews.json),
mapped to the four services. English text is used only where a rendering was
already published on the live Profile site; otherwise the client's Arabic is
shown with a note, never a machine translation passed off as theirs."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# published English renderings, keyed by the review number in reviews.json
EN = {
    1: "Islam is a professional in his work and carries out what is required in the most complete way.",
    3: "A thousand thanks, tremendous work, and precision and speed in the work.",
    4: "I'd like to thank him for the excellent, professional work. He built the Excel dashboard efficiently, in record time, with high accuracy and no mistakes. Clear and flexible to deal with, service beyond expectations.",
    18: "My creative and well-mannered brother Islam. I am honored to write this message to give an excellent rating for your great performance on your task. You stood out with mastery and creativity in every aspect of the work, and you were always committed to achieving the goals with high efficiency.",
    46: "If you are a project owner looking for someone honest, an artist in his craft, who knows how to listen, then Islam is the only choice: professionalism in the work, precision with the deadlines, and he understands his craft well.",
    54: "I swear by God, I strongly recommend him. I wanted to thank him from all my heart for all the help he gave me with the Excel files. His dedication and commitment to teaching me everything from A to Z was truly amazing, and his expert guidance was extremely valuable.",
}

NAMES_EN = {
    "معتصم ا": "Mutasim A.", "خالد ج": "Khaled G.", "محمد ا": "Mohammed A.",
    "يحيى ج": "Yahya G.", "حمد ش": "Hamad S.", "معديه ر": "Muaddiyah R.",
    "رقية ا": "Ruqayya A.", "عبير ا": "Abeer A.", "اسامة ا": "Osama A.",
    "خالد ذ": "Khaled Z.", "حمد ا": "Hamad A.", "بيت ا": "Bait A.",
    "شهد م": "Shahd M.", "نيفين د": "Niveen D.", "هاني ح": "Hany H.",
    "فهد ا": "Fahd A.", "محمد ي": "Mohammed Y.", "خالد ا": "Khalid A.",
    "الاء ا": "Alaa A.", "ضيف ا": "Guest", "ماريا A": "Maria A.",
    "ام يوسف B": "Umm Youssef B.", "عبدالعزيز ا": "Abdulaziz A.",
    "مبارك م B": "Mubarek M. B.", "Mubarek م B": "Mubarek M. B.",
}

WORK = {
    "excel": ("لوحة إكسل تفاعلية", "Excel dashboard"),
    "excelfile": ("ملف إكسل لإدارة البيانات", "Excel data file"),
    "looker": ("لوحة Looker Studio", "Looker Studio dashboard"),
    "training": ("تدريب إعداد لوحة إكسل", "Excel dashboard training"),
    "powerbi": ("لوحة Power BI", "Power BI dashboard"),
}


def _key(service):
    if "إكسيل خاص" in service:
        return "excel"
    if "داتا ستوديو" in service:
        return "looker"
    if "ملف اكسيل احترافي" in service:
        return "excelfile"
    if "تعلم إعداد" in service:
        return "training"
    return "excel"


def load():
    with open(os.path.join(HERE, "data", "reviews.json"), encoding="utf-8") as fh:
        raw = json.load(fh)
    out = []
    for r in raw:
        k = _key(r["service"])
        try:
            rating = float(r["rating"])
        except (TypeError, ValueError):
            rating = 5.0
        out.append({
            "n": r["n"],
            "name_ar": r["name"],
            "name_en": NAMES_EN.get(r["name"], r["name"]),
            "rating": r["rating"],
            "stars": max(1, min(5, int(rating))),
            "text_ar": r["text"].strip(),
            "text_en": EN.get(r["n"], ""),
            "key": k,
            "work_ar": WORK[k][0],
            "work_en": WORK[k][1],
        })
    return out


ALL = load()


def for_key(key):
    return [r for r in ALL if r["key"] == key]


def distribution(items):
    d = {5: 0, 4: 0, 3: 0, 2: 0, 1: 0}
    for r in items:
        d[max(1, min(5, r["stars"]))] += 1
    return d
