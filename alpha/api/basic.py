#API -->Application programming interface,set of rules or protocol that allow multiple software (system) to communicate each other


#type of Api in term of release policy
#public Api(open Api): accessbile by everyone without restriction :Open weather api
#partner Api : with in organization and with patner ship company(suppose bank allow payment integration for any merchant)
#private api : with in an organization

#json:javascripts object notation : which is used to store and transfer  into server and browser
#json is pure string format that help to understand data in both server

#json.dumps() --> it convert python data type  to json
#json.loads() -->it convert json format to python data type(dictionary)
# import json
# a={
#     "name":"sujan",
#     "age":99
# }
# print(type(a))
# print(a)

# var=json.dumps(a)
# print(var)
# print(type(var))

# v=json.loads(var)
# print(v)
# print(type(v))


#requests : python requests is a popular library that is used for making http request to interact with web service or api
import requests #pip install requests


def show(country):
    url=f"https://disease.sh/v3/covid-19/countries/{country}"
    data=requests.get(url).json()
    print(data['cases'])
    
    
# show("india")


def github(username):
    url=f"https://api.github.com/users/{username}/repos"
    data=requests.get(url).json()
    for i in data:
        print(i['name'])
    
    
# github('codewithjhabilal')


# def weather(city):
#     url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=bf22686cf11682e29d657b984d138978"
#     param={'units':"metric"}
#     data=requests.get(url,param).json()
#     print(f"{city} temperature is {data['main']['temp']} degree celcius") #kelvin
#     print(f"and description is {data['weather'][0]['description']}")
    
# weather("jiri")

