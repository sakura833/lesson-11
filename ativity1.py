class parent(object):
    def __init__(self, name, idumber):
        self.name = name
        self.idumber = idumber

    def display(self):
        print( self.name)
        print( self.idumber)

class employee(parent):
    def __init__(self, name, idumber, salary, post):
        super().__init__(name, idumber)
        self.salary = salary
        self.post = post


        parent.__init__( self,name, idumber)


a = employee('penguin', 20210401, 15000, "intern")

a.display()
