set1={1,2,3,4,5,6,7,8,9,10}
print("set 1:",set1)
set2={"a","b","c","d","e","f","g","h","i","j"}
print("set 2:",set2)
set3=set([1,2,3,4,5])
print("set 3:",set3)
set3.pop()
print("set 3:",set3)
set3.add(6)
print("set3:",set3)
print("intersection",set1.intersection(set3))
print("union",set1.union(set3))