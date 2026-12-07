# keys=['Ten', 'Twenty', 'Thirty']
# values=[10,20,30]
# dct={}
# for i in range(len(keys)):
#     dct[keys[i]]=values[i]
# print(dct)


# dct={'a':100, 'b':200, 'c':300}
# if 200 in dct.values():
#     print("Bor")
# else:
#     print("Yoq")


# dct={1:10, 2:20, 3:30, 4:55, 5:25}
# katta=max(dct, key=dct.get)
# kichik=min(dct, key=dct.get)
# del dct[katta]
# del dct[kichik]
# print(dct)



# dict1={1:10, 2:20}
# dict2={3:30, 4:40}
# dict3={9:90, 7:70}
# dict1.update(dict2)
# dict1.update(dict3)
# print(dict1)



# dct={'data1':100, 'data2':-54, 'datat3':247}
# katta=sum(dct.values())
# print(katta)


# UY ISHI 



data = [
    {"full_name":"Eugene Elsmor","company":"Kazu","position":"Electrical Engineer","salary":"$4440.86"},
    {"full_name":"Joni Stredder","company":"JumpXS","position":"Environmental Tech","salary":"$870.05"},
    {"full_name":"Terri-jo Fulham","company":"Tagchat","position":"Assistant Media Planner","salary":"$1992.55"},
    {"full_name":"Priscilla Pandya","company":"Youopia","position":"Help Desk Operator","salary":"$3715.95"},
    {"full_name":"Wolfy Swanborough","company":"Topiclounge","position":"Recruiter","salary":"$1045.61"},
    {"full_name":"Raleigh Ratter","company":"Zoozzy","position":"Graphic Designer","salary":"$602.41"},
    {"full_name":"Anastasia Winward","company":"Avaveo","position":"Cost Accountant","salary":"$3641.42"},
    {"full_name":"Dorry Vasyunichev","company":"Fivebridge","position":"Junior Executive","salary":"$2035.05"},
    {"full_name":"Richy Cleft","company":"Jamia","position":"Sales Associate","salary":"$912.98"},
    {"full_name":"Zack Record","company":"Oyonder","position":"Social Worker","salary":"$2492.23"},
    {"full_name":"Lissy Newns","company":"Riffwire","position":"Developer II","salary":"$1177.79"},
    {"full_name":"Audrye Churchyard","company":"Photospace","position":"Environmental Tech","salary":"$4125.83"},
    {"full_name":"Timothy Seligson","company":"Riffpath","position":"Compensation Analyst","salary":"$1271.94"},
    {"full_name":"Brandie Rogeon","company":"Riffpath","position":"Analyst Programmer","salary":"$1911.09"},
    {"full_name":"Dane Rugg","company":"Twimm","position":"Associate Professor","salary":"$2200.72"},
    {"full_name":"Mick Jeduch","company":"Realblab","position":"Executive Secretary","salary":"$1154.20"},
    {"full_name":"Rowland Christofol","company":"Mycat","position":"Senior Cost Accountant","salary":"$1119.94"},
    {"full_name":"Sibella Abrahams","company":"Minyx","position":"Internal Auditor","salary":"$4023.25"},
    {"full_name":"Layne Thomel","company":"Centimia","position":"Research Associate","salary":"$4073.17"},
    {"full_name":"Demetris Clemenzi","company":"Tagopia","position":"Human Resources Manager","salary":"$1530.37"},
    {"full_name":"Kerstin Devon","company":"Katz","position":"Senior Quality Engineer","salary":"$1305.61"},
    {"full_name":"Brandon Burgwyn","company":"Mydeo","position":"Physical Therapy Assistant","salary":"$1325.58"},
    {"full_name":"Dyana Crosby","company":"Riffpath","position":"Payment Adjustment Coordinator","salary":"$1501.54"},
    {"full_name":"Harald Voller","company":"Riffpedia","position":"Accountant I","salary":"$4397.60"},
    {"full_name":"Nollie Phipard-Shears","company":"Aimbo","position":"Legal Professor","salary":"$3172.57"},
    {"full_name":"Gaynor Dannohl","company":"Riffpath","position":"Administrative Assistant II","salary":"$3035.89"},
    {"full_name":"Tome Bensen","company":"Yamia","position":"Assistant Professor","salary":"$3677.10"},
    {"full_name":"Jessey Anshell","company":"Bubblemix","position":"Registered Nurse","salary":"$2782.66"},
    {"full_name":"Valentijn Melbury","company":"Bluejam","position":"Statistician I","salary":"$1308.43"},
    {"full_name":"Rochelle Andrejevic","company":"Riffpath","position":"VP Product Management","salary":"$1734.61"}
]

# count=1
# for i in data:
#     if  i['position']=='Human Resources Manager':
#         count+=1
# print(count)

# oylik=0
# for i in data:
#     if i['company']=='Riffpath':
#         oylik+=float(i['salary'].replace('$', ""))
# print(oylik)


# oylik=0
# for i in data:
#     if i['full_name'].startswith('K'):
#         oylik=float(i['salary'].replace('$',""))*2
# print(oylik)




# for i in data:
#     ism=i.pop('full_name')
#     i['FIO']=ism
# print(data)



# count = 0
# for i in data:
#     if 'Assistant' in i['position']:
#         count += 1
# print(count)




# for i in data:
#     i['position'] = i['position'].replace('Assistant', 'Junior')