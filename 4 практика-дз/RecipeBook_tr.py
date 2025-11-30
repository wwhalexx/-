from RecipeBook import RecipeBook

recipes = RecipeBook()
recipes.add_recipe("Борщ", 60)
recipes.add_recipe("Омлет", 10)
recipes.add_recipe("Паста", 20)

print("Рецепты в книге:")
for dish, time in recipes.recipes:
    print(dish, "-", time, "мин.")

count = recipes.recipe_count()
print("Всего рецептов:", count)

recipes.remove_recipe("Омлет")

print("Рецепты после удаления омлета:")
for dish, time in recipes.recipes:
    print(dish, "-", time, "мин.")

count = recipes.recipe_count()