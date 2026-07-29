#binary data types :it is used to handle raw binary data(sequence of byte) rather then text
#file handling ,networking ,low level 

#bytes data types :sequence of integer in the range of 255
#represent in byte 
#one byte -->0-255
#2 byte --> s^16
#immutable

#unit of  data
#bit -->0,1
#byte --> 8 bits
# KB -->1024 byte
#mb -->1024 kb
#1 gb -->1024 mb
#1 tb -->1024 gb

a=bytes([1,2,3,4])
# print(a)
# print(a[0])
# print(type(a))
# a[0]=9
# print(a)


#bytearray --> it is similar to byte data types  but it is mutable
# var=bytearray([1,2,3])
# var[0]=6
# print(var)
# print(type(var))

#memory size :
a=b"hello"

# print(type(a))
print(a[0]) #
b=memoryview(a)
print(type(b))
print(b[0]) #no extra memory 

