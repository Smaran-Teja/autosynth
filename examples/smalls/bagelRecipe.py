from synth.lib.synthfunc import *
from synth.lib.synthexpect import *
from synth.lib.synthdepend import *

#expected code:
"""def complete_recipe(self):
        # Calculate missing ingredients to meet the proportions
        if self.flour is None:
            self.flour = 20 * (self.salt + self.yeast)
        elif self.water is None:
            self.water = self.flour

        if self.salt is None:
            self.salt = self.flour / 20 - self.yeast
        elif self.yeast is None:
            self.yeast = self.flour / 20 - self.salt

        if self.malt is None:
            self.malt = self.yeast

        print("Auto-completed bagel recipe:")
        print(f"Flour: {self.flour}")
        print(f"Water: {self.water}")
        print(f"Yeast: {self.yeast}")
        print(f"Salt: {self.salt}")
        print(f"Malt: {self.malt}"))"""

"""concidering the abstract class below, design a method that is responsible for 
calculating and filling in the missing ingredient values to create a complete bagel recipe that 
adheres to the specified proportions if some of the ingredient values were not provided during
the instantiation of the class:"""

class ABagelRecipe:
    def __init__(self, flour=None, water=None, yeast=None, salt=None, malt=None):
        self.flour = flour
        self.water = water
        self.yeast = yeast
        self.salt = salt
        self.malt = malt

        # Check if the proportions are within the specified limits
        if all(ingredient is not None for ingredient in [self.flour, self.water, self.salt, self.yeast, self.malt]):
            if (
                abs(self.flour - self.water) <= 0.0001
                and abs(self.salt + self.yeast - self.flour / 20) <= 0.0001
                and abs(self.yeast - self.malt) <= 0.0001
            ):
                print("Perfect bagel recipe created!")
            else:
                print("Bad proportions for a perfect bagel!")
        else:
            self.complete_recipe()

        
@synthfunc
@synthdepend(ABagelRecipe)
# Test case 1: Providing all ingredients correctly - passes
@synthexpect({"flour": 100, "water": 100, "yeast": 5, "salt": 5, "malt": 5}, "Perfect bagel recipe created!")
@synthexpect({"flour": 100, "water": 100}, '"Perfect bagel recipe created!')

#@synthexpect((9.7, 6.2, 2.1), "portions for a perfect bagel!")
def completeRecipe(self):
    """using the abstract class ABagelRecipe, finish the method which is responsible for 
calculating and filling in the missing ingredient values to create a complete bagel recipe that 
adheres to the specified proportions if some of the ingredient values were not provided during
the instantiation of the class. make sure you observe the math in the abstract class. For the print
statment, you should list all ingredients with their corresponding values you were provided
 as well as the ones you computed"""


"""This is the resulting function synthesized by OPEN AI on attempt 4:
def completeRecipe(ingredients):
    "Using the abstract class ABagelRecipe, finish the method which is responsible for 
    calculating and filling in the missing ingredient values to create a complete bagel recipe that 
    adheres to the specified proportions if some of the ingredient values were not provided during
    the instantiation of the class. Make sure you observe the math in the abstract class. For the print
    statement, you should list all ingredients with their corresponding values you were provided
    as well as the ones you computed"
    
    recipe = ABagelRecipe(**ingredients)

    if any(ingredient is None for ingredient in [recipe.flour, recipe.water, recipe.yeast, recipe.salt, recipe.malt]):
        if recipe.flour is None:
            recipe.flour = recipe.water
        if recipe.water is None:
            recipe.water = recipe.flour
        if recipe.yeast is None:
            recipe.yeast = recipe.flour / 20 - recipe.salt
        if recipe.salt is None:
            recipe.salt = recipe.flour / 20 - recipe.yeast
        if recipe.malt is None:
            recipe.malt = recipe.yeast

    print(f'"flour": {recipe.flour}, "water": {recipe.water}, "yeast": {recipe.yeast}, "salt": {recipe.salt}, "malt": {recipe.malt}')
    if (
        abs(recipe.flour - recipe.water) <= 0.0001
        and abs(recipe.salt + recipe.yeast - recipe.flour / 20) <= 0.0001
        and abs(recipe.yeast - recipe.malt) <= 0.0001
    ):
        return "Perfect bagel recipe created!"
    else:
        return "Bad proportions for a perfect bagel!"""