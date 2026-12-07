# a=input("Sozlarni ket ketmalikda kiriting:  ")
# b=tuple(a.split())
# new=[]
# for i in b:
#     if len(i)>=5:
#         new.append(i)
# print(new)


# lst=[(1,3), (0,2,0),(1,1,1), (0,4), (1,9)]
# new=[]
# sum=0
# for i in lst:
#     new.append(sum(i))
# print(new)


# tpl=[(1,2), (2,3),(3,4)]
# new=[]
# for i in tpl:
#     new.append(list(i))
# print(new)


# tpl=('ada', 212, False, 'aziza')
# for i in tpl:
#     s=str(i)
#     if s[0]==s[-1]:
#         print(i, "Polindrom")
#     else:
#         print(i, "Polindrom emas")


# tpl=[(1,2,3), (2,2), (3,0,0)]
# print(tpl[::-1])


# tpl=[(1,2), (3,4), (8,9)]
# a=[]
# b=[]
# for i in tpl:
#     a.append(i[0])
#     b.append(i[1])
# c=[tuple(a), tuple(b)]
# print(c)


# lst=[(0,2,0,0), (0,3,2,2),(1,3,2,4,3), (4,1,2,4)]
# new=[]
# for i in lst:
#     for x in i:
#         new.append(i.count(x))


# UY ISHI 


# lst=[1,2,33,5,6,7,7]
# n=int(input("son kiriting: "))
# for i,x in enumerate(lst):
#     for j,y in enumerate(lst):
#         if i>j and x+y==n:
#             print(f" {i} {j}")


# lst=[1,4,6,8]
# new=[]
# for i in lst:
#     new.append(i*2)
# print(new)


# lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
# new=[]
# for i,x in enumerate(lst):
#     new.append(x[::-1]+(100,))
# print(new)



# lst = [(), (), ('',), (), ('a', 'b'), (), ('a', 'b', 'c'), (), ('d',)]
# new=[]
# for i in lst:
#     if len(i)>0:
#         new.append(i)
# print(new)


# lst = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
# new=[]
# for i,x in enumerate(lst):
#     chunmadim


# s = "python 3.0"
# tpl=tuple(s)
# print(tpl)


# lst=[1,2,3,4]
# n=input("Soz kiriting: ")
# new=[]
# for i in lst:
#     s=str(i)
#     new.append(n+s)
# print(new)


# lst=input("Matn kiriting: ").split()
# new=sorted(lst, key=len)
# print(new)


# lst = [12, 'salom', 4.5, 'dunyo', True]
# new=[]
# for i in lst:
#     if type(i)==(str):
#         new.append(i)
# new.sort()
# print(new)



# lst = ['salom', 23, 'dunyo', 5, 100, 'python']
# raqam=[]
# soz=[]
# for i in lst:
#     if type(i)==str:
#         soz.append(i)
#     else:
#         raqam.append(i)
# print(soz)
# print(raqam)



# lst = [(3, 10), (1, 20), (2, 30)]
# new = sorted(lst)
# print(new)


# lst = [1, 2, 3, 4]
# new=[]
# for i in lst:
#     new.append(i*i)
# print(new)


# lst = ['salom', 'dunyo', 'python']
# new=[]
# for i in lst:
#     new.append(i[0].upper()+i[1::])
# print(new)


# t = (1, 2, 3, 4, 5)
# sum=0
# for i in t:
#     sum+=i
# print(sum)