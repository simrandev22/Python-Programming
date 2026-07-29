#dictionary -->collection of data items(data structure) that have key-value pair,mutable,order(after 3.7 version),not allow duplicate allow

a={
    "name":"sujan",
    "age":99
    
    }

a["email"]="sujan@gamil.com"
# a.update({"email":"suja@gmail.com","age":100})
# print(a)
# a=dict(name="sujan",age=99)
# print(a)
# print(type(a))

# print(a["nam"])
# print(a.get('name',"data is not found")) 

# print(len(a))
# print(a.keys())
# print(a.values())
# print(a.items())


# a={
#     "name":"sujan",
#     "age":99,
#     "email":"sujan@gmail.com"
    
#     }

# a.clear()
# del a["name"]
# a.pop('name')
# a.popitem()
# a.setdefault("email","ram@gmail.com")
# print(a)

# b=[1,2,3,4]
# v={}.fromkeys(b,"sujan")
# print(v)



#nested dictionary : 

# var={
#     'roll no 1':{
#         "name":"sujan",
#         "age":99
#     },
#     "roll no 2":{
#         'name':"ram",
#         "age":77
#     }
# }

# print(len(var))
# print(var["roll no 2"]['name'])




data={
   "weather": [
      {
         "id": 501,
         "main": "Rain",
         "description": "moderate rain",
         "icon": "10d"
      }
   ],
   "main": {
      "temp": 284.2,
      "feels_like": 282.93,
      "temp_min": 283.06,
      "temp_max": 286.82,
      "pressure": 1021,
      "humidity": 60,
      "sea_level": 1021,
      "grnd_level": 910
   },
 
}


# a=data["main"]['temp']
# print(a)



# a=[1,2,3,4,["sujan","ram"]]
# # print(a[4])

# # b=a
# # b=a.copy() #shallow copy
# import copy
# b=copy.deepcopy(a) #deepcopy

# a[4].append("hello")
# print(a)
# print(b)

# a={
#    "roll no 1":[{'greeting':"good morning"},"ram","hari"]
# }

# print(a['roll no 1'][1])

