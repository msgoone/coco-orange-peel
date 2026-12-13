import os

RECIPE = """Orange-Peel Coco - 51 drops, 10 ml, ready in 48 hours
Need: 10 ml spray bottle, dropper, 1.5 tsp (7.5 ml) perfumer's alcohol or 190-proof vodka, 1 strip fresh orange peel (no white pith), oils below.
Base first: 6 drops patchouli, 2 vetiver, 6 vanilla, 8 white musk. Swirl 10 seconds - the warm skin smell that lasts.
Heart: 6 May rose, 5 jasmine, 4 lychee. Swirl; it should turn rosy and juicy, not soapy.
Top last: 8 Sicilian orange, 6 bergamot (FCF). Add the peel, cap, shake 20 seconds.
Rest 48 hours in a dark cupboard, shaking daily, then fish the peel out. No month-long wait: the peel gives the bright first spray while oils settle.
Patch-test inside the elbow; keep from flame. One spray per wrist - citrus sparkle, rose-lychee heart, patchouli-vanilla-musk trail."""


def main():
    assert 1 <= len(RECIPE) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
