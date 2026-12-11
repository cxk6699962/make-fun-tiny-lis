import sys,bisect as B
d=[]
for x in map(int,sys.stdin.read().split()):
 i=B.bisect_left(d,x);d[i:i+1]=[x]
print(len(d))
