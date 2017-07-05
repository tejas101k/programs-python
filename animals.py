sounds = {"dog": "woof", "cat": "meow", "cow": "moo"}
animal = input("which animal ")
if animal in sounds:
    print(animal + " makes " + sounds[animal])
else:
    print("unknown animal")
