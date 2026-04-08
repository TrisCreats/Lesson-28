class India():
    def capital(self):
        print("New Delhi is the capital of India.")

    def language(self):
        print("Hindi is the most widely spoken language of India.")

    def type(self):
        print("India is a developing country.")

class Nepal():
    def capital(self):
        print("Kathmandu is the capital of Nepal")

    def language(self):
        print("Nepali is the most widely spoken language of Nepal.")

    def type(self):
        print("Nepal is a beautiful developing country.")

obj_ind = India()
obj_Nep = Nepal()

for country in (obj_ind, obj_Nep):
    country.capital()
    country.language()
    country.type()