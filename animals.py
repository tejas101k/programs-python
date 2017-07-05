sounds = {"dog": "woof", "cat": "meow", "cow": "moo", "pig": "oink"}
animal = input("enter animal name ")
if animal in sounds:
    print(animal + " makes " + sounds[animal])
else:
    print("unknown animal")
