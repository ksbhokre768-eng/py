class animal:
    def __init__(self ,name ,species):
        self.name=name
        self.species=species
        # make_sound(self)
    def make_sound(self):
        print("sound made by animal is")

class dog(animal):
    def __init__(self, name, breed):
        animal.__init__(self ,name, species="dog")
        self.breed=breed

    def make_sound(self):
        print( "bark")


d=dog("dog" , "labra")
a=animal("dog" ,"dog")
d.make_sound()
a.make_sound()
