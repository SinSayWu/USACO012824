rooms = int(input())
potionOrder = [int(x) for x in input().strip().split()]
paths = []
parents = [0]*rooms
for _ in range(rooms - 1):
    path = [int(x) for x in input().strip().split()]
    paths.append(path)
    parents[path[1] - 1] = path[0]


endpoints = list(range(1, rooms + 1))
midpoints = []
for [beg, end] in paths:
    midpoints.append(beg)
for room in midpoints:
    if room in endpoints:
        endpoints.remove(room)

numTraversals = len(endpoints)
potionOrder = potionOrder[:numTraversals]

traversals = []
for endpoint in endpoints:
    node = endpoint
    trip = [node]
    while node != 1:
        node = parents[node - 1]
        trip.append(node)
    traversals.append(trip)

for i in range(numTraversals):
    x = 0
    while x < len(traversals[i]):
        if traversals[i][x] not in potionOrder:
            traversals[i].pop(x)
            x -= 1
        x += 1

i = 0
while i < numTraversals:
    if traversals[i] == []:
        traversals.pop(i)
        numTraversals -= 1
        i -= 1
    i += 1

print(len(traversals))

'''print(f"Rooms: {rooms}")
print(f"potionOrder: {potionOrder}")
print(f"Paths: {paths}")
print(f"Endpoints: {endpoints}")
print(f"Parents list: {parents}")
print(f"Traversals: {traversals}")'''
