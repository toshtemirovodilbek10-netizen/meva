# son=input("Uch xonali son kiriting: ")
# if son==son[::-1]:
#     print("Plindrom ")
# else:
#     print("Not polindrom ")

# a=int(input("Birinchi son: "))
# b=int(input("Ikkinchi son: "))
# c=int(input("Uchunchi son: "))
# if a>b>c:
#     print(f"{c*2}  {b*2}  {a*2} ")
# elif a<b<c:
#     print(f"{a*2} {b*2} {c*2}")
# else:
#     print(f" {a*-1} {b*-1} {c*-1} ")


# a=int(input("Mahsulot 1 narxi: "))
# b=int(input("Mahsulot 2 narxi: "))
# c=int(input("Mahsulot 3 narxi: "))
# sum=a+b+c
# if sum>100:
#     print(f"{sum*10+sum}")
# elif sum>200:
#     print(f"{sum*15+sum}")
# else:
#     print(f"{sum*20+sum}")



# a=int(input("Birinchi son: "))
# b=int(input("Ikkinchi son: "))
# c=int(input("Uchunchi son: "))
# mus=0
# man=0
# if a>0:
#     mus=+1
# elif a<0:
#     man=+1
# if b>0:
#     mus=+1
# elif b<0:
#     man=+1
# if c>0:
#     mus=+1
# elif c<0:
#     man=+1
# print(f"Manfiy sonlar: {man}")
# print(f"Musbat sonlar: {mus}")



# a,b,c,d=map(int, input("Torta son kiriting: ").split())

# max=a
# if a>b  and a>c and a>d:
#     max=a
# if b>a and b>c and b>d:
#     max=b
# if c>a and c>b and c>d:
#     max=c
# if d>a and d>b and d>c:
#     max=d 
# print(f"Eng katta son: {max}")


# UY ISHI


# n = int(input("n ni kiriting: "))
# sum = 0
# for i in range(1, n + 1):
#     daraja = i ** i
#     sum = sum + daraja

# print(sum)

# for i in range(1, 201):
#     print(i)
#     if i == 18:
#         print("bu sizning yoshingiz")


# for son in range(100, 1000):
#     a = son // 100        
#     b = son // 10 % 10    
#     c = son % 10          

#     if a == b or a == c or b == c:
#             print(son)


import random

n = int(input("n ni kiriting: "))
son = random.randint(1, n)   
A = False

for i in range(3):
    taxmin = int(input("Taxminingiz: "))
    if taxmin == son:
        A = True
        

if A:
    print("winner")
else:
    print("looser")