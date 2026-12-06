input = None
with open('input.txt') as f:
	input = [int(line.strip()) for line in f.readlines()]

map = {}
for item in input:
	if map.get(item) is not None:
		map[item] = map[item] + 1
	else:
		map[item] = 1

sorted_map = sorted(map.items(), key = lambda item: item[1], reverse=False)

a, b, c = [v[0] for v in sorted_map[:3]]

print (a*b*c)

