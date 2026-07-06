numTest = int(input())
for _ in range(numTest):
    cows, queryNum, maxC = [int(x) for x in input().strip().split()]
    cScores = [int(x) for x in input().strip().split()]
    queries = []
    for i in range(queryNum):
        queries.append([int(x) for x in input().strip().split()])

    x = 0
    while x < queryNum:
        if cScores[queries[x][1] - 1] != 0:
            queries.pop(x)
            queryNum -= 1
            x -= 1
        x += 1

    queries1 = [x[1] for x in queries]
    for x in range(cows):
        if cScores[x] != 0:
            continue
        if cScores[x] in queries1:
            continue
        cScores[x] = 1

    for query in queries:
        cScores[query[1] - 1] = max(cScores[:query[0]]) + 1

    imp = False
    for i in range(cows):
        if cScores[i] == 0:
            cScores[i] = 1
        elif cScores[i] > maxC:
            imp = True
            break

    '''print(cows, queryNum, maxC)
    print(cScores)
    print(queries)'''
    if not imp:
        print(*cScores)
    else:
        print(-1)