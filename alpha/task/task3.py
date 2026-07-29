# Project 1 : English to Nepali Dictionary
# o Create a simple English to Nepali dictionary using python dictionaries
# o Allow the user to enter English word and display their Nepali
# tranlations
# o Handle cases where the word is not found in the dictionary

value={
    "mother":"आमा",
    "sujan":"सुजन",
    "love":"माया"
}

user=input(" enter English word to convert into nepali :  ") #user='love

# print(value[user])
print(value.get(user,"data is not found"))

