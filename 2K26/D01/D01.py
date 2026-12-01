INPUT_FILE="input"
data=list(map(int,open(INPUT_FILE).read().split()))

# SILVER (PART 1)
d={}
for x in data:
    if x in d: d[x]+=1
    else: d[x]=0
d = sorted(d.items(), key=lambda item: item[1], reverse=True)
first3 = d[0][0]*d[1][0]*d[2][0]
print(first3)

# GOLD (PART 2)
last3 = d[-1][0]*d[-2][0]*d[-3][0]
print(last3)