sounds = {"dog": "woof", "cat": "meow", "cow": "moo", "pig": "oink", "duck": "quack"}
print("animal sound game")
animal = input("enter animal name ")
if animal in sounds:
    print(animal + " makes " + sounds[animal])
else:
    print("i dont know that animal")
