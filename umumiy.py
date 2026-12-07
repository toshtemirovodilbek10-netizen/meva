# def salom():
#     return "Salom dunyo\n"
# print(salom()*3)


# def salom_ber(ism):
#     print("Salom",ism)
# salom_ber("Umida")



# def qosh(a,b):
#     return a+b
# print(qosh(3,5))


# def aniqlash (a:int):
#     if a%2==0:
#         print(True)
#     else:
#         print(False)

# print(10)



# def max(a,b,c):
#     if a>b and a>c:
#         print(a)
#     elif b>a and b>c:
#         print(b)
#     else:
#         print(c)
# max(5,3,8)


# def daraja(a:int, b:int):
#     natija=a**b
#     print(natija)
# daraja(5,3)



# def min_max(lst):
#     for i in lst:
#         kichik=min(lst)
#         katta=max(lst)
#     print(katta,kichik)
# min_max([3,7,5,1,9,5])


# def yigindi(lst):
#   sum=0
#   for i in lst:
#     sum+=i
#     return(sum)
# print(yigindi[6,4,8,2,6,4])


# def unli(satr):
#     count=0
#     new=satr.lower()
#     for i in new:
#      if  "aouie" in i:
#         count+=1
#         return count
# print(unli("Uzbekistan"))
        


# def matn(a):
#     for i in a:
#         new=a[::-1]
#     return new
# print(matn(78569))


# def tub(a:int):
#     if a%a==0 and a&1==0:
#         print(True)
#     else:(False)
# print(tub(25))


# def matn(a:str):
#     d={}
#     for i in a:
#         if i not in  d:
#             d[i]=1
#         else:
#             d[i]+=1
#     return d
# print(matn("w3resource"))


# def son(K:int, a:int):
#     new="K"+"a"
#     return int(new)
# print(son(9, 6532))


# def teskari(a:str):
#     new=[]
#     soz=a.split()
#     for i in soz:
#         c=i[::-1]
#         new.append(c)
#     return(new)
# print(teskari("The London is the capital of the Great Britian "))


# d1={'a':100, 'b':200, 'c':300}
# d2={'a':300, 'b':200, 'd':400}
# new={}
# for i in d1:
#     for x in d2:
#         if i==x:
#             new[i]=d1[i]+d2[i]


# def unique (lst):
#     new=[]
#     for i in lst:
#         if "@" in i:
#             domen=i.split("@")[1]
#             if domen not in new:
#                 new.append(domen)
#     return(new)
# print(unique(["user1@gmail.com", "user2@gmail.ru", "user3@gmail.uz"]))



# def fan(lst):
#     count=0
#     new=[]
#     for i in lst:
#         if i not in new:
#             count+=1
#             new.append(i)
#         else:
#             count+=1
#     return(new)
# print(fan(["math","physic","english","physic","biology","math"])


# ptr=open("salom.txt", "w")
# ptr.write("Salom dunyo")
# ptr.close()


# ptr=open("salom.txt")
# print(ptr.read())
# ptr.close()


# ptr=open("ism.txt","w")
# ptr.write(("Ali\n")*3)
# ptr.close()



        








    
