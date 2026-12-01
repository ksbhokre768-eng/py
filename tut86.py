a=True
print(a:=False)

num=[1,2,3,4,5]
while(n:=len(num))>0:
    print(num.pop())

foods=list()
while (food := input("what do you like?: ")) !="quit":
    foods.append(food)