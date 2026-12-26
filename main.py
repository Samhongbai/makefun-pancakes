from pathlib import Path

recipe = "I whisk two cups flour, two teaspoons baking powder, a pinch of salt and sugar with one and a half cups milk, one egg and melted butter, rest ten minutes, then ladle onto a medium-hot buttered pan and flip once bubbles pop and edges look matte."
output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(recipe, encoding="utf-8")
