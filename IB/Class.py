# class Pet:
#     def __init__(self, name, color, age, species):
#         self.color = color
#         self.age = age
#         self.species = species
#         self.name = name
#     def make_noises(self, sound):
#         print(f"{self.name}: {sound}")
#     def __str__(self):
#         return f"This {self.species} is called {self.name[0].upper()}{self.name[1:]}, is {self.age} years old, and is {self.color}. "

# mark = Pet("mark", "black", 16, "cat")
# ethan = Pet("ethan", "black", 2, "donkey")
# aaron = Pet("aaron", "black", 69, "monkey")

# mark.make_noises("*moaning noises*")
# ethan.make_noises("*dump noises*")
# aaron.make_noises("*monkey noises*")

# print(mark)
# print(ethan)
# print(aaron)


class Date:
    def __init__(self, day, month, year):
        self.month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        self.leap_days = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        self.month_names = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

        if month < 0 or month > 12:
            raise ValueError

        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0): 
            if day < 1 or day > self.leap_days[month]:
                raise ValueError
        elif day < 1 or day > self.month_days[month]:
            raise ValueError
        self.day = day
        self.month = month
        self.year = year
    def __str__(self):
        month = self.month_names[self.month]

        if self.year < 0:
            if self.day == 1:
                return f"This day is the {self.day}st of {month}, {abs(self.year)} B.C."
            if self.day == 2:
                return f"This day is the {self.day}nd of {month}, {abs(self.year)} B.C."
            if self.day == 3:
                return f"This day is the {self.day}rd of {month}, {abs(self.year)} B.C."
            return f"This day is the {self.day}th of {month}, {abs(self.year)} B.C."
        if self.day == 1:
            return f"This day is the {self.day}st of {month}, {abs(self.year)} A.D."
        if self.day == 2:
            return f"This day is the {self.day}nd of {month}, {abs(self.year)} A.D."
        if self.day == 3:
            return f"This day is the {self.day}rd of {month}, {abs(self.year)} A.D."
        return f"This day is the {self.day}th of {month}, {abs(self.year)} A.D."

today = Date(12, 11, 2026)
birthday = Date(7, 5, 2010)
secret = Date(3, 12, 2011)

print(today)
print(birthday)
print(secret)