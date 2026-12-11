import math,sys,os
def tile(lon,lat,z):
    n=2**z; x=(lon+180)/360*n; la=math.radians(lat); y=(1-math.log(math.tan(la)+1/math.cos(la))/math.pi)/2*n; return x,y
jobs=[]
for (l0,l1,a0,a1,z) in [(-18,89,8.5,47.5,7),(33.4,37.9,30.6,34.9,10),(42.9,48.2,22.9,27.6,10),(41.6,44.0,15.8,18.2,10)]:
    x0,y0=tile(l0,a1,z); x1,y1=tile(l1,a0,z)
    for x in range(int(x0),int(x1)+1):
        for y in range(int(y0),int(y1)+1):
            jobs.append((z,x,y))
os.makedirs('/workspace/scholars-atlas/geo/dem',exist_ok=True)
with open('/workspace/scholars-atlas/geo/dem/list.txt','w') as f:
    for z,x,y in jobs: f.write(f"{z}/{x}/{y}\n")
print(len(jobs))
