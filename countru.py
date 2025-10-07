# Class 1
class India():
    def capital(self):
        print("New Delhi is the capital of India.")

    def language(self):
        print("Hindi is the most widely spoken language of India.")

    def type(self):
        print("India is a developing country.")


# Class 2
class America():
    def capital(self):
         print("Washington DC is the capital of America")

    def language(self):
        print("English spoken in every country in the world")

    def type(self):
        print("America is on of the most developed country in the world.")

        # Object Creation
obj_ind = India()
obj_usa = America()

# Common Interface
for country in (obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()
