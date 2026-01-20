class India():
    def capital(self):
        print("Capital is New Dheli")
    def language(self):
        print("Hindi is the most spoken language")
    def type(self):
        print("Is a developing country")
class USA():
    def capital(self):
        print("Capital is Washington D.C")
    def language(self):
        print("English is the most spoken language")
    def type(self):
        print("Is a developed country")
objind = India()
objusa = USA()
for country in (objind, objusa):
    country.capital()
    country.language()
    country.type()
