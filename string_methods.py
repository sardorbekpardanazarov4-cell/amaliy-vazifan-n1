def relation_to_luke(name):
    if name == "Darth Vader":
        return "Luke, men sening otangman."
    elif name == "Leia":
        return "Luke, men sening opangman."
    elif name == "Han":
        return "Luke, men sening kuyov akangman."
    elif name == "R2D2":
        return "Luke, men sening robotingman."
    else:
        return "Bunday ism mavjud emas."

# Testlar
print(relation_to_luke("Darth Vader"))  # Luke, men sening otangman.
print(relation_to_luke("Leia"))         # Luke, men sening opangman.
print(relation_to_luke("Han"))          # Luke, men sening kuyov akangman.
print(relation_to_luke("R2D2"))         # Luke, m
