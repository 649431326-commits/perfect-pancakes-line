import os

LINE = (
    "Mix 1 cup flour, 2tsp baking powder, ½tsp each soda+salt; fold ¾cup "
    "buttermilk, 1 egg, 2tbsp oil till lumpy, rest 10min, sugar-dust medium "
    "pan, fry till bubbles pop, flip once for caramel-lace edges."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
