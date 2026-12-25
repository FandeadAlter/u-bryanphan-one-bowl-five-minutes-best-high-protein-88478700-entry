import os

ENTRY = (
    "Toss 1 cup shredded leftover chicken + cool cucumber in satay sauce—"
    "2 tbsp peanut butter, soy, lime, honey, sriracha—"
    "crushed peanuts atop: sweet-spicy crunch, ~42g protein, 4 min."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
