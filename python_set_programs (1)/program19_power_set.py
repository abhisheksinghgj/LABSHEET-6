import itertools
s = {1, 2, 3}
power_set = [set(i) for i in itertools.chain.from_iterable(itertools.combinations(s, r) for r in range(len(s)+1))]
print(power_set)