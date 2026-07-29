#set -->it is  a collection of data items(data structure) which is mutable ,unorder,donot allow duplicate value

# a={5,"sujan",1,4,5,6}
# print(type(a))
# print(a)

# a.add("david")
# a.update({'david',99})
# a.clear()
# del a
# a.remove("ram")
# a.discard("ram")
# a.pop()
# print(a)

# a={1,2,3,4,5}
# b={7,8,9}

# c=a.intersection(b)
# c=a.union(b)
# c=a.difference(b)
# c=b.difference(a)
# print(c)


# print(a.issuperset(b))
# print(a.issubset(b))
# print(a.isdisjoint(b))


# a={1,2,3,4,5}
b={2,4,6,8}

# c=a.symmetric_difference(b)
# a.symmetric_difference_update(b)
# print(a)


#frozenset()
a=frozenset({1,2,3,4,5})
c=a.intersection(b)
print(c)

print(type(a))
