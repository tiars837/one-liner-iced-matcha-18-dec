import os
import shutil

ENTRY = (
    "Iced Matcha Latte (346 g): Sift 4 g ceremonial matcha into a bowl. "
    "Add 60 g water at 75°C and whisk in a fast W motion for 20 seconds "
    "until a glossy foam forms. Stir 12 g honey into 180 g cold milk until "
    "dissolved. Fill a glass with 90 g ice, pour in the sweet milk, then "
    "slowly pour the matcha over the back of a spoon so it layers on top. "
    "Tip: keep the water at 75°C, never boiling — hotter water turns "
    "matcha bitter. Stir once before drinking."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(target, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 500 and written.strip()


if __name__ == "__main__":
    main()
