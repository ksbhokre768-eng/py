class vector:
    def __init__(self ,x  ,y, z):
        self.i=x
        self.j=y
        self.k=z

    def __str__(self):
        return f"{self.i}i +{self.j}j +{self.k}k"

    def __add__(self,x):
        return f"{self.i +x.i}i +{self.j +x.j}j +{self.k +x.k}k"


v1=vector(3,4,5)
print(v1)
v2=vector(5,4,5)
print(v2)
print(v1+v2)
