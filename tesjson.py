import json

x=[1,2,3,4,5,6]

with open ('coolguypro.json','w') as sus:
    json.dump(x,sus)

with open ('coolguypro.json','r') as test:
    y=json.load(test)
print(y)