# Accessing and modifying data:
# 1. The traditional way: make the data private and use getters and setters:
# 2. Properties

from datetime import datetime

class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.password = password

    def get_email(self):
        print(f"Email accessed at {datetime.now()}")
        return self._email

    def set_email(self, new_email):
        if "@" in new_email:
            self._email = new_email
        else:
            raise NameError("Invalid Email")



user1 = User("Iyynes", "iyyn@gmail.com", "yfcgafhkbf")
print(user1.get_email())
user1.set_email("iyynes@gmail.com")
print(user1.get_email())
# "The Consenting Adults" philosophy