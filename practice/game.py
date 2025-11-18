# for i in range(1,11,2):
#  print(i)
# for i in ("narendra"):   
#     print(i) 
# for i in [12,21,2,2212,122]:   
#     print(i) 





import random
a=random.randint(1,100)
# print(a)
jackpot=a
guess=int(input("chutiye bata ab "))
counter=1
while guess !=jackpot:
    if guess<jackpot:
        print("chutiye jayada laga")
    else:
        print("chutite kam laga")
    guess=int(input("vapis bata lavdi"))
    counter+=1
print("sahi hai chutiye")
print("you took",counter,"itni bar tune choda")
    