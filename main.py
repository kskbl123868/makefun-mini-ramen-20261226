from pathlib import Path

RECIPE = (
    "Fry 1 tbsp white miso in 2 tsp butter until toffee brown, "
    "whisk in 350ml chicken stock, simmer 3 min, "
    "ladle over 100g fresh ramen boiled 90s and drained, "
    "then top with corn, scallions and a jammy egg."
)

if __name__ == "__main__":
    Path("/output/entry.txt").write_text(RECIPE, encoding="utf-8")
