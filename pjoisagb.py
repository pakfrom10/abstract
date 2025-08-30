

class oman ():
    def capital(self):
        print("the capital of oman is where i am")
    def languge(self):
        print("the languge of oman is the one i am still trying to learn and only know how to say monster the only word usefull")
    def type(self):
        print("who gonna ask plus if you want to know its gulf  nbbbbbbbbbbbbn")


class america ():
    def capital(self):
        print("the capital of america is where i am")
    def languge(self):
        print("the languge of america is the one i am still trying to learn and only know how to say nothing the only word usefull")
    def type(self):
        print("who gonna ask plus if you want to know its it has technologia ")


obj_oman=oman()
obf_am=america()

#polymorphism

for country in(obj_oman,obf_am):
    country.languge()
    country.capital()
    country.type()
        