# Create a Animal class: attributes -> eyes, legs, ears, etc.
# methods-> to get input the user(like-info in above program), sound, move,etc.
class Animal:
    def get_info(self):
        self.name = input("Enter animal name:")
        self.eyes = int(input("Eyes:"))
        self.legs = int(input("Legs:"))
        self.ears = int(input("Ears:"))

    def sound(self):
        print(self.name, "makes sound")
    def move(self):
        print(self.name, "moves with", self.legs, "legs")
a = Animal()
a.get_info()
a.sound()
a.move()