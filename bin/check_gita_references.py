"""Check the paired Gita blocks against the verse numbers printed in the source."""

import re

from pipeline import HERE, clean, read_json, span


MARKER = re.compile(r"।।\s*(\d+)\s*\.\s*(\d+(?:\s*[-–—]\s*\d+)?)\s*।+")


def positions(unit):
    normalized = re.sub(r"\s+", "", str(unit)).replace("–", "-").replace("—", "-")
    start, end = span(normalized)
    return range(start, end + 1)


def audit(corpus, source_rows):
    indexed = {}
    markers = set()
    for row in source_rows:
        chapter, unit = int(row["chapter"]), str(row["verse"])
        expected = [(chapter, verse) for verse in positions(unit)]
        printed = [
            (int(number), verse)
            for number, label in MARKER.findall(row["sanskrit"])
            for verse in positions(label)
        ]
        if printed != expected:
            raise ValueError(f"Gita {chapter}.{unit}: printed verse numbers differ from source metadata")
        markers.update(printed)
        pair = (clean(row["sanskrit"]), clean(row["translation"]))
        if indexed.setdefault((chapter, unit), pair) != pair:
            raise ValueError(f"Gita {chapter}.{unit}: conflicting source pairs")

    seen = set()
    for block in corpus["records"]:
        chapter = int(block["chapter"])
        keys = [(chapter, reference["unit"]) for reference in block["source_references"]]
        if not keys or len(set(keys)) != len(keys) or seen.intersection(keys):
            raise ValueError(f"Gita block {chapter}:{block['unit']}: missing or repeated source reference")
        seen.update(keys)
        sanskrit, english = zip(*(indexed[key] for key in keys))
        if clean(block["ot_devanagari"]) != " ".join(sanskrit) or clean(block["nt"]) != " ".join(english):
            raise ValueError(f"Gita block {chapter}:{block['unit']}: text differs from its numbered sources")

    if seen != indexed.keys():
        raise ValueError("Gita reading blocks do not cover every numbered source pair")
    return len(markers), len(corpus["records"])


if __name__ == "__main__":
    directory = HERE / "india-bhagavad-gita"
    corpus = read_json(directory / "corpus.json")
    source_rows = [
        row
        for source in corpus["sources"]
        for row in read_json(directory / source["path"])
    ]
    verses, blocks = audit(corpus, source_rows)
    print(f"Bhagavad Gita: {verses} printed verse positions verify {blocks} bilingual blocks.")
