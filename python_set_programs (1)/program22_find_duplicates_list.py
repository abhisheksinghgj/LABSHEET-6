lst = [1, 2, 2, 3, 3, 4]
dupes = {x for x in lst if lst.count(x) > 1}
print(dupes)