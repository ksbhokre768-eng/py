class employee:
    def __init__(self , name):
        self.name=name

    def show(self):
        print (f"the employee is {self.name}")

class dancer:
    def __init__(self , dance):
        self.dance=dance 
    def show(self):
        print (f"the dance is {self.dance}")

class danceremployee(employee , dancer):
    def __init__(self, name ,dance):
        self.name=name
        self.dance=dance


o=danceremployee("yash" ,"rock")
print(o.dance)
print(o.name)
o.show()
print(danceremployee.mro() )
        
        

            
    