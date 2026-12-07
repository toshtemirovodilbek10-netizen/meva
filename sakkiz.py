# import json
# ptr=open("math.txt","w")
# lst=[
#     {
#         "name": "Ali",
#         "second": "Karimov",
#         "age": 2,
#         "subjects":["Matematika", "Ingliz tili"]
#     },
#     {
#         "name": "Valie",
#         "second": "mardonov",
#         "age": 1,
#         "subjects":["Ona-tili", "rus tili"]
#     },
#     {
#         "name": "Oxun",
#         "second": "Boboyev",
#         "age": 3,
#         "subjects":["Tarix", "Matematika"]
#     },
#     {
#         "name": "Ravshan",
#         "second": "Karimov",
#         "age": 2,
#         "subjects":["Geometriya", "Fizika"]
#     }
# ]
# json.dump(lst,ptr)
# ptr.close()



# import json
# with open("math.txt","r") as ptr:
#     data=json.load(ptr)
# for i in data:
#     if "Matematika" in i['subjects']:
#         print(i['name'], i['second'])


# import json
# lst=[]
# n=int(input("Nechta mahsulot kirtasiz: "))
# for i  in range(n):
#     name=input("Nomini kiriting: ")
#     price=int(input("Narhini kiriting: "))
#     count=int(input("Miqdorini kiriting: "))
#     lst.append({"nom":name, "narx":price, "son":count})

# with open("text.json","w") as ptr:
#     json.dump(lst,ptr)

# with open("text.json","r") as ptr:
#     data=json.load(ptr)
# x=0
# for a in data:
#     x+=a[count]*a[price]
# print(x)


# import json
# lst=[]
# n=int(input("Nechta shahar kiritasiz: "))
# for i in range(n):
#     name=input("Shahar nomini kiriting: ")
#     number=int(input("Aholisini kiriting: "))
#     lst.append({"Nomi":name, "Aholisi":number})
# with open("city.json", "w") as ptr:
#     json.dump(lst,ptr)
# with open("city.json", "r") as ptr:
#     data=json.load(ptr)
# katta=data[0]["Aholisi"]
# for x in data:
#     if x["Aholisi"]>katta:
#         katta=data[0]
# print(katta["Nomi",katta["Aholisi"]])

# import json
# with open("fayl.json","r") as ptr:
#     data=json.load(ptr)
# lst=[]
# for i in data:
#     if i["price"]>500 and i["price"]<1000:
#         lst.append([i["id"],i["material"]])
# print(lst)


# import json
# with open("fayl.json","r") as ptr:
#     data=json.load(ptr)
#     n=input("Mahsulot nomini kiriting: ")
#     new=[]
# for i in data:
#     if n == i["material"] and i["is_available"]:
#         new.append(i["price"])
# new.sort()
# print(new)


# import json
# with open("fayl.json","r") as ptr:
#     new=[]
#     data=json.load(ptr)
#     for i in data:
#         if i["is_available"]==False and i["price"]<1000:
#             new.append(i["material"])
#     print(new)


# UY ISHI


# import json
# with open("orders.json","r") as ptr:
#     orders=json.load(ptr)

# max=0
# max_id=""

# for i in orders:
#     total=0
#     for x in i["items"]:
#         total+=x["price"]*x["quantity"]
#     print(f"umumiy summa:{total}")
#     if total>max:
#       max=total
#       max_id=i["customer_name"]
# print(f"Eng kop  buyurtma qiliga user {max_id}: {max}")


# import json
# with open("menu.json","r") as ptr:
#     overall=json.load(ptr)
   
#     for i in overall:
#         if i["category"]=="Pizza":
#             print(i)
    
# max=0
# max_name=""
# min=9999
# min_name=""
# for i in overall:
#         if i["price"]>max:
#             max=i["price"]
#             max_name=i["name"]
#         if i["price"]<min:
#             min=i["price"]
#             min_name=i["name"]

# print(f"Eng arzon taom: {min_name} {min}\n")
# print(f"Eng qimmat taom: {max_name} {max}\n")



# import json
# with open("tickets.json","r") as ptr:
#     overall=json.load(ptr)

# for i in overall:
#     if i["from"]=="Tashkent":
#         print(i)

# max=0
# max_name="" 
# min=9999
# min_name=""
# for i in overall:
#     if max<i["price"]:
#         max=i["price"]
#         max_name=i["flight"]
#     if min>i["price"]:
#         min=i["price"]
#         min_name=i["flight"]
# print(f"Eng qimmat reys {max_name}: {max}")
# print(f"Eng arzon reys {min_name}: {min}")



# import json
# with open("weather.json","r") as ptr:
#     overall=json.load(ptr)

# for i in overall:
#     print(f"{i['city']}: {i['temperature']}°C, namlik {i['humidity']}%")

# max_temp=-999
# max_city=""
# min_temp=999
# min_city=""

# for i in overall:
#     if i["temperature"]>max_temp:
#         max_temp=i["temperature"]
#         max_city=i["city"]
#     if i["temperature"]<min_temp:
#         min_temp=i["temperature"]
#         min_city=i["city"]

# print(f"Eng issiq shahar: {max_city} ({max_temp}°C)")
# print(f"Eng sovuq shahar: {min_city} ({min_temp}°C)")
# total=0
# for i in overall:
#     total+=i["temperature"]

# average=total/len(overall)
# print(f"O'rtacha harorat: {average}°C")



# import json
# with open("students.json","r") as ptr:
#     overall=json.load(ptr)

# for i in overall:
#     if "Phyton" in i["courses"]:
#         print(i["name"])

# new={}
# for i in overall:
#     for x in i["courses"]:
#         if x in new:
#             new[x]+=1
#         else:
#             new[x]=1
# print(new)

    
    









