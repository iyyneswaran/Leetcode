class Dog:
    def __init__(self, name, breed, owner):
        self.name = name
        self.breed = breed
        self.owner = owner

    def bark(self):
        print("Whoof whoof")

class Owner:
    def __init__(self, name, address, contact_number):
        self.name = name
        self.address = address
        self.phone_number = contact_number

    
owner1 = Owner("Iyynes", "meow street", '345-678')
dog1 = Dog("Bruce", "Scottish Terrier", owner1)
dog1.bark()
print(dog1.name)
print(dog1.breed)
print(dog1.owner.name)


owner2 =  Owner("Srinidhi", "mental street", '949-878')
dog2 = Dog("Freya", "Greyhound", owner2)
dog2.bark()
print(dog2.name)
print(dog2.breed)
print(dog2.owner.name)
