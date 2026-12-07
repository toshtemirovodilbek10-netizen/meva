# ptr=open("test.txt", "r")
# data=ptr.read().split("\n")
# count=0
# dct={}
# for i in data:
#     bolak=i.split(",")
#     if bolak[-1] not in dct:
#         dct[bolak[-1]]=1
#     else:
#         dct[bolak[-1]]+=1
# print(dct)

# ptr.close()



# ptr=open("test.txt", "r")
# data=ptr.read().split("\n")
# lst=[]
# for i in data:
#     bolak=i.split(",")
#     if bolak[1].lower() in "visa":
#         if bolak not in lst:
#             lst.append(bolak)
# lst.sort()

# print(lst)


# ptr.close()



# ptr=open("test.txt", "r")
# data=ptr.read().split("\n")
# lst=[]
# for i in data:
#     bolak=i.split(",")
#     if bolak[0]!="Karta_raqami" and bolak[0]!="":
#          count=0
#          for r  in "1234567890":
#            if r in bolak[0]:
#               count+=1
#          if count==10:
#             lst.append([bolak[0],bolak[2],bolak[4],bolak[5]])     
# print(lst)

# ptr.close()



# ptr = open("internet.txt", "r")

# data = ptr.read().split("\n")

# for qator in data:
#     bolak = qator.split(',')
#     for iktalik in bolak[-2].split("-"):
#         if iktalik.isdigit():
#             break
#     else:
#         print(bolak[-2])

# ptr.close()



# UY ISHI

f = open("moshina (2).txt", "r")
qatorlar = f.read()[1:]
f.close()

brendlar = []
davlatlar = []
for qator in qatorlar:
    q = qator.strip().split(",")
    brendlar.append(q[4])
    davlatlar.append(q[7])

a = max(set(brendlar), key=brendlar.count)
print("Eng ko'p brend:", a)

d = []
for i in range(len(brendlar)):
    if brendlar[i] == a:
        d.append(davlatlar[i])

print("Eng ko'p davlat:", max(set(d), key=d.count))
print("Eng kam davlat:", min(set(d), key=d.count))
