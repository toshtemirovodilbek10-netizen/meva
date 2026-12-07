# list=[True, "Salom",5, 5.6]
# for i in range(len(list)):
#     list[i]=type(list[i])
# print(list)

# n=int(input("Nechi marta aylansi: "))
# list=[]
# for i in range(n):
#     son=int(input(f" {i+1} Son kiriting: " ))
#     list.append(son)
# new=[]

# for i, x in enumerate(list):
#     if i%2==0:
#         new.append(x**2)
#     else:
#         new.append(x**3)
# print(f"Original qiymat: {list}")
# print(f"Ozgargan qiymat: {new}")


# a=int(input("Nechta son kiritiasiz: "))
# new=[]
# for b in range(a):
#     son=int(input(f"{b+1}-son kiriting: "))
#     new.append(son)

# print(new)


# a=int(input("Nechta son kiritiasiz?"))
# new=[]
# for b in range(a):
#     son=int(input(f"{b+1}-son kiriting: "))
#     new.append(son)
# new=list(set(new))
# new.sort(reverse=True)
# print(new[1])




# UY ISHI

# list=[1,'abx', 22, 45, 2356, 'a', 'pqr']
# count=0
# for i in range(len(list)):
#     if type(list)==int:
#       count+=1
# print(count)


# list=[ 22, 34, 'abd', -2, 4.6, 'rt', -7]
# new=[]
# for i in range(len(list)):
#     if type(list(i))==int or float:
#         new.append(list(i))

# print(max(new))


# list=['abc', 'xyz', 'bolib', 'aba', '1221']
# count=0
# for i in range(len(list)):
#     if len(list(i)>=2 and  i[0]==i[-1]):
#         count+=1
# print(count)


# list=[True, "Salom", 5, 5.6]
# for i in range(len(list)):
#     print(f"class- {type (list[i])}")


# list=[7, 8, 1, 3, 4, 6, 7, 5]
# new=[]
# for i in range(len(list)):
#     if list(i)%2==0:
#         new.append(list[i]**2)
#     elif:
#         new.append(list[i]**3)

# print(new)




# list=[2, 1, -4, -9, 0, -5, 8, 3]
# new=[]
# for i in range(len(list)):
#     new.append(list[i])
# new=list(set(new))
# new.sort(reverse=True)

# print(new)


# a=[1, 1, 3, 4, 4, 5, 6, 7]
# b=[0, 1, 2, 3, 4, 4, 5, 7, 8]
# avr=(sum(a)+sum(b))//17
# print(avr)


# list=["ada", 212, False, 4567, "aziza"]
# for i in range(len(list)):
#     a=str(list[i])
#     if a[0]==a[-1]:
#         print("Polindrom")
#     else:
#         print("Polindrom emas")


royxat = [1, 4, 7, 9]

if royxat == sorted(royxat):
    print("o'sish")
elif royxat == sorted(royxat, reverse=True):
    print("kamayish")
else:
    print("tartibsiz")




