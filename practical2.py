class Rectangle:
    def _init_(self,length,width):
     self.length=length
     self.width=width

    def area(self):
       return self.length*self.width
    
    def perimeter(self):
       return 2*(self.length+self.width)
    
rect = Rectangle(3,5)
print("Area:", rect.area())
print("Perimeter:", rect.perimeter())
print("Length/Width:", rect.length / rect.width)
