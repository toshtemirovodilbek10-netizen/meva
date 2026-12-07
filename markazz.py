import json
with open("markaz.json") as ptr:
   new=json.load(ptr)

for i in new["branches"]:
   print(i['name'])
    