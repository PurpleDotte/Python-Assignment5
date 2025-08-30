#Activity 1
#Base class
class Creature:
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
        
    def attack(self):
        return f"{self.name} attacks in a generic way."

#Subclass        
class Mythical_Creature(Creature):
    def __init__(self, name, habitat, ability):
        super().__init__(name, habitat)
        self.__ability = ability    #encapsulation: private attribute
        
    #getter method
    def get_ability(self):
        return self.__ability
    
    #setter method
    def set_ability(self, new_ability):
        self.__ability = new_ability

    #Polymorphism
    def attack(self):
        return f"{self.name} uses the mythical ability: {self.__ability}!"
    
#Test class    
griffin = Mythical_Creature("Griffin", "Sky Mountains", "Whirlwind Claws")

print(griffin.attack())  # Griffin uses the mythical ability: Whirlwind Claws!

# Update the ability using the setter
griffin.set_ability("Blinding Screech")

# Access the ability using the getter
print(griffin.get_ability())  # Blinding Screech

print(griffin.attack())  # Griffin uses the mythical ability: Blinding Screech!
