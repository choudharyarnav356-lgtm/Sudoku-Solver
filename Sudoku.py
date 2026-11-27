import sys; args = sys.argv[1:]
import time

puzzles = open(args[0]).read().splitlines()
groups = []
neighbors = {}

def setGlobals(pzl):
    h = int(width ** 0.5)
    while width % h != 0:
        h -= 1
    w = width // h

    for r in range(width):
        groups.append([r * width + c for c in range(width)])

    for c in range(width):
        groups.append([r * width + c for r in range(width)])

    for r in range(0, width, h):
        for c in range(0, width):
            if c % w == 0:
                groups.append([(r + i) * width + c + j for i in range(h) for j in range(w)])

    for i in range(width * width):
        neighbors[i] = []
        temp = i
        while(temp%width > 0):
            neighbors[i].append(temp-1)
            temp = temp - 1
        temp = i
        while(temp%width < width-1):
            neighbors[i].append(temp+1)
            temp = temp + 1
        temp = i
        while(temp>=width):
            neighbors[i].append(temp-width)
            temp = temp - width
        temp = i
        while(temp < width*(width-1)):
            neighbors[i].append(temp+width)
            temp = temp + width
        for group in groups[2*width:3*width]:
            if i in group:
                for nbr in group:
                    if nbr != i and nbr not in neighbors[i]:
                        neighbors[i].append(nbr)

def isInvalid(pzl, p):
    for nbr in neighbors[p]:
        if pzl[nbr] == pzl[p]:
            return True
    return False

def potential(pzl):
    p = pzl.index(".")
    possibles = list(symset)
    for nbr in neighbors[p]:
        if pzl[nbr] in possibles:
            possibles.remove(pzl[nbr])
    PPot = len(possibles)
    if PPot <= 1:
        return (p, possibles)
    newPPot = 0
    newP = pzl.find(".",p+1)
    while(newP != -1):
        newPossibles = list(symset)
        for nbr in neighbors[newP]:
            if pzl[nbr] in newPossibles:
                newPossibles.remove(pzl[nbr])
        newPPot = len(newPossibles)
        if(newPPot<PPot):
            p = newP
            PPot = newPPot
            possibles = newPossibles
            if PPot <= 1:
                return (p, possibles)
        newP = pzl.find(".",newP+1)
    return (p, possibles)

def findBestSym(pzl, choices):
    for group in groups:
        missing = list(symset)
        for i in group:
            if pzl[i] in missing:
                missing.remove(pzl[i])
        for sym in missing:
            newChoices = []
            for i in group:
                if pzl[i] == ".":
                    valid = True
                    for nbr in neighbors[i]:
                        if pzl[nbr] == sym:
                            valid = False
                            break
                    if valid:
                        newChoices.append((i, sym))
            if len(newChoices) < len(choices):
                choices = newChoices
                if len(choices) <= 1:
                    return choices
    return choices

def bruteForce(pzl, p=-1):
    if p!=-1 and isInvalid(pzl,p):
        return ""
    if "." not in pzl:
        return pzl

    a = potential(pzl)
    p = a[0]
    intChoices = a[1]
    choices = [(p, str(x)) for x in intChoices]
 
    if len(choices) > 1:
        choices = findBestSym(pzl, choices)

    for pos, choice in choices:
        newPzl = pzl[:pos] + choice + pzl[pos + 1:]
        result = bruteForce(newPzl, pos)
        if result:
            return result
    return ""

def checkSum(pzl):
    total = 0
    for ch in pzl:
        total += ord(ch) - ord(min(pzl))
    return total

for i, pzl in enumerate(puzzles, 1):
    width = int(len(pzl) ** 0.5)
    groups = []
    neighbors = {}

    symset = "".join(sorted(set(pzl) - {"."}))
    if len(symset) < width:
        symset = "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:width]

    setGlobals(pzl)
    start = time.time()
    result = bruteForce(pzl)
    elapsed = time.time() - start

    pre = f"{i:>3}: "
    print(pre + pzl)
    print(" " * len(pre) + result, checkSum(result) if result else 0, f"{elapsed:.3f}s")

#Arnav Choudhary, pd.3, 2028
