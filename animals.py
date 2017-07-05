sounds = {"dog": "woof", "cat": "meow", "cow": "moo"}
animal = input("which animal ")
if animal in sounds:
    print(animal + " says " + sounds[animal])
else:
    print("dont know")
