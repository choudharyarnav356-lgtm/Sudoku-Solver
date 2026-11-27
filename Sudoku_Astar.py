import sys; args = sys.argv[1:]
import math
import time

starting = time.time()
pzlLst = open(args[0]).read().splitlines()
h_lookUp = {} # lookUp[ch][p] = distance of tile ch sitting at position p compared to goal
nbr_lookUp = []

def buildNeighbors(goal):
    c = math.ceil(math.sqrt(len(goal)))
    r = math.floor(math.sqrt(len(goal)))
    for p in range(len(goal)):
        row = p//c
        col = p%c
        neighbors = []
        if row > 0:   neighbors.append(-c)   #up
        if row < r-1: neighbors.append(c)    #down
        if col > 0:   neighbors.append(-1)   #left
        if col < c-1: neighbors.append(1)    #right
        nbr_lookUp.append(neighbors)

def buildLookup(goal):  #makes look-up table for Manhattan distance
    c = math.ceil(math.sqrt(len(goal)))
    for g, ch in enumerate(goal):   #g=position in goal
        if ch == '_': continue      #underscore not part of Manhattan distance
        h_lookUp[ch] = [abs(p//c - g//c) + abs(p%c - g%c) for p in range(len(goal))]   #p is position of ch in pzl

def possible(pzl, goal):   #checks parity to see if puzzle can be solved
    c = math.ceil(math.sqrt(len(goal)))
    gLoc = {Ch:p for p, Ch in enumerate(goal)}   #dictionary  character: index in goal
    inv = 0  #inversion count
    for i in range(len(pzl)):
        for j in range(i+1, len(pzl)):
            if gLoc[pzl[i]] > gLoc[pzl[j]]:
                inv += 1
    pB = pzl.index('_')    #blank position in pzl
    gB = goal.index('_')   #blank position in goal
    dist = abs(pB//c - gB//c) + abs(pB%c - gB%c)   #blank's row distance + column distance
    return (inv + dist) % 2 == 0

def h(pzl, goal):    #finds manhattan distance between puzzle and goal
    return sum(h_lookUp[ch][p] for p, ch in enumerate(pzl) if ch != '_') #gets distance using look-up table for each non '_' char and sums to get Manhattan distance
    '''
    old code
    c = math.ceil(math.sqrt(len(goal)))
    gLoc = {Ch:p for p, Ch in enumerate(goal) if Ch!='_'} #dictionary  character: index in goal
    total = 0
    for p, ch in enumerate(pzl):
        if ch=='_': continue
        total+=abs(p//c - gLoc[ch]//c)+abs(p%c - gLoc[ch]%c)   # total += row distance + column distance 
    return total
    '''
def aStar(start, goal, indx):  #indx is which puzzle is being solved
    c = math.ceil(math.sqrt(len(goal)))
    if start == goal:
        ending = time.time()
        print(f"{indx}: {start} len 0 in {ending - starting:.3g}s: G")
        return
    if not possible(start, goal):
        ending = time.time()
        print(f"{indx}: {start} len X in {ending - starting:.3g}s: x")
        return
    openSet = []
    openSet = [[] for i in range(91)]  #instanstiates empty lists in openSet
    fMin = h(start, goal)     #f value of start
    openSet[fMin].append((0, start, None, fMin))  #tuples contain: (level, node, parent, h)
    closedSet = {}
    while fMin<91:
        if not openSet[fMin]:
            fMin+=1
            continue
        lvl, node, parent, hVal = openSet[fMin].pop() #since openSet[fMin] returns a list .pop() is used, since f values are same which tuple gotten from list doesn't matter
        if(node in closedSet): continue
        closedSet[node] = parent
        if node == goal: return condensedPath(constructPathFromGoalToRoot(node, closedSet), goal, indx)
        for nbr, dh in neighbors(node, goal, closedSet):  #dh stands for delta h
            newH = hVal + dh       #new h is old h value plus delta h
            openSet[lvl+1+newH].append((lvl+1, nbr, node, newH))  # f = lvl+1+newH

def neighbors(node, graph, closedSet):
    def swap(node, movement):  #returns new node as a string after applying movement
        n = list(node)
        n[ind] = n[ind+movement]
        n[ind+movement] = "_"
        return "".join(n)
    n = []
    ind = node.index("_")
    for i in nbr_lookUp[ind]:        #for every possible shift
        nbr = swap(node,i)
        if nbr not in closedSet:
            ch = node[ind+i]      #tile that moves into the blank spot
            n.append((nbr, h_lookUp[ch][ind] - h_lookUp[ch][ind+i]))  #neighbor node, delta h
    return n
def constructPathFromGoalToRoot(node, closedSet):
    n = [node]
    while closedSet.get(node):
        node = closedSet.get(node)
        n.append(node)             #by end of while loop n is all nodes in path going goal to start
    n.reverse()                    #after reversing is start to goal
    return n
def condensedPath(n, goal, indx):
    c = math.ceil(math.sqrt(len(goal)))
    r= math.floor(math.sqrt(len(goal)))
    path = ""
    for i in range(len(n)-1):
        #checks to see direction of movement by calculating index of node and next node then using that to get row and col number
        ind1 = n[i].index('_')
        ind2 = n[i+1].index('_')
        row1 = ind1//c   
        col1 = ind1%c
        row2 = ind2//c
        col2 = ind2%c
        if(col2-col1==1):
            path+='R'
        elif(col2-col1==-1):
            path+='L'
        elif(row2-row1==1):
            path+= 'D'
        elif(row2-row1==-1):
            path+='U'
    ending = time.time()
    print(f"{indx}: {n[0]} len {len(n)-1} in {ending - starting:.3g}s: {path}")
buildNeighbors(pzlLst[0])
buildLookup(pzlLst[0])
for i in range (len(pzlLst)):
    aStar(pzlLst[i],pzlLst[0],i)

#Arnav Choudhary, pd.3, 2028
