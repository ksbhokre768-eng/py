import time

# def usingwhile():
#     i=0
#     while i<5000:
#         i=i+1
#         print(i)

# def usingfor():
#     i=0
#     for i in range(5000):
#         i=i+1
#         print(i)
# init=time.time()
# usingfor()
# print(time.time()-init())


# init=time.time()
# usingwhile()
# print(time.time()-init())




print("hii")
time.sleep(3)

print("this line is printed after 3 seconds")

t=time.localtime()
formated_time=time.strftime("%Y-%m-%d %H:%M:%S" , t)
print(formated_time)