class RecipeBook:

    def __init__(self):
        self.recipes = []

    def add_recipe(self, name, minutes):
        self.recipes.append((name, minutes))

    def remove_recipe(self, name):
        for recipe in self.recipes:
            if recipe[0] == name:
                self.recipes.remove(recipe)
                break
    
    def recipe_count(self):
        return len(self.recipes)
    
    
