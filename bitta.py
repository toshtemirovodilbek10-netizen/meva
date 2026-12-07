# lst=[True, "salom",5, 5.6]
# for i in lst:
#   print(type(i))


# lst=[7,8,1,3,4,7,5]
# kaskad=lst.copy()
# for i in len(kaskad):
#     if i%2==0:
#         kaskad[i]=kaskad[i]**2
#     else:
#         kaskad[i]=kaskad[i]**3
# print(lst)
# print(kaskad)


# lst=[9,9,8,5,9,0,3,0,2,5,0,7,0,4]
# a=[]
# for i, x in enumerate(lst):
#     if 0 in lst:
#         a.append(0)
# print(a)



# a=int(input("Nechta son kiritzasiz: "))
# lst=[]
# for i in range(a):
#     son=int(input("son kiriting: "))
#     lst.append(son)
# lst=set(lst)
# print(lst)


# lst=[1,4,7,3,5,9,0,4,6,7,3]
# a=[]
# for i,x in enumerate(lst):
#     if lst.index(x)==i:
#         a.append(x)
# print(a)


# lst=[11,33,50]
# a=[]
# for i,x in enumerate(lst):
#     a.append(str(x))
# print(a)
# print(int("".join(a)))


# a=[0,1,2,3,4,5,6]
# b=[0,1,2,3,4,5,6,7,8,9]
# avr=max(a)//len(a)
# avr2=max(b)//len(b)
# print((avr+avr2)//2)


# lst=['ada', 212, False, 'aziza', 345]
# for i,x in enumerate(lst):
#     a=str(x)
#     if a==a[::-1]:
#       print(a,"Polindrom")
#     else:
#        print(a,"Polindrom emas")


# lst=['abc', 'xyz', 'bolib', 'aba','1221']
# count=0
# for i, x in enumerate(lst):
#     s=str(x)
#     if s[0]==s[-1]:
#         count+=1
# print(count)



# lst=[23,44,56,99,111,23,54]
# a=[]
# for i, x in enumerate(lst):
#     if x%2!=0:
#         a.append(x)
# print(a)


# lst=[[1,2,3], [4,5,6], [9,27], [2,0,10],[0,1],[1],[2,2,2]]
# a=[]
# n=-999
# for i in lst:
#     if len(i)>3 and sum(i)>n:
#        n=sum[i]
#        a=i
# print(a)



# lst=[1,2,3]
# a=[]
# for i, x in enumerate(lst):
#     s=str(x)
#     a.append(s)
# son=int("".join(a))+1
# b=[]
# for k in str(son):
#     b.append(int(k))
# print(b)


# a=[1,1,2,3,5,8,13,21,34,55,89]
# b=[1,2,3,4,5,6,7,8,9,10,11,12,13]
# c=[]
# for i in a:
#     for x in b:
#         if i == x and i not in c:
#             c.append(i)
# print(c)


# lst=[5,3,8,1]
# if  lst==sorted(lst):
#     print("O'sish")
# elif lst==sorted(lst, reverse=True):
#     print("Kamayish")
# else:
#     print("Tartibsiz")


# UY ISHI 

# lst=[1, 'abcd', 3, 1.2, 4, 'xyz', 5, 'pqr', 7, -5, -12.22]
# count=0
# for i in lst:
#     if type(i)==int:
#         count+=1
# print(count)


# lst=[1, 'abcd', 3, 1.2, 4, 'xyz', 5, 'pqr', 7, -5, -12.22]
# a=-999
# for i in lst:
#     if int(type(i))>a:
#        a=i
# print(a)


# lst=['abc', 'xyz', "bo'lib", 'aba', '1221']
# count=0
# for i in lst:
#     if len(i)>=2 and i[0]==i[-1]:
#         count+=1
# print(count)


# lst=[True, "Salom", 5, 5.6]
# for i in lst:
#     print(type(i))


# lst=[7, 8, 1, 3, 4, 6, 7, 5]
# a=[]
# for i,x in enumerate(lst):
#     if i%2==0:
#         a.append(i*i)
#     else:
#         a.append(i*i*i)
# print(lst)
# print(a)



# a=[1, 1, 3, 4, 4, 5, 6, 7]
# b=[0, 1, 2, 3, 4, 4, 5, 7, 8]
# avr=0
# for i,x in enumerate(a):
#     for k,l in enumerate(b):
#         avr=len(x+l)//len(i+k)
# print(avr)


# lst=["ada", 212, False, 4567, "aziza"]
# a=[]
# for i in lst:
#     s=str(i)
#     if s[0]==s[-1]:
#         print(s,"Polindrom")
#     else:
#         print(s,"Polindrom emas")


# lst=[5, 3, 8, 1]
# if lst==sorted(lst):
#     print("O'sish tartibi")
# elif lst==sorted(lst,reverse=True):
#     print("Kamayish tartibi")
# else:
#     print("Tartibsiz")


# lst=[3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
# a=[]
# umumiy=[]
# for i in lst:
#     if i==0:
#         a.append(i)
#         lst.remove(0)
# umumiy=lst+a
# print(umumiy)



# lst=[[2, 15, 4], [19, 24, 11], [7, 9, 5], [10, 3, 1]]
# a=[]
# for i,x in enumerate(lst):
#     for k,l in enumerate(x):
#         if k%2!=0:
#             x[k]=l*l
# print(lst)
# print(a)



