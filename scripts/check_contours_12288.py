"""Exhaustive check of contour rim connectivity and fill nesting on all 65,535 nonempty subsets of a 4x4 grid."""
W=6
universe=(1<<(W*W))-1
def bit(x,y):return 1<<(y*W+x)
inner=[bit(x,y) for x in range(1,W-1) for y in range(1,W-1)]
mask=sum(inner)
left=sum(bit(0,y) for y in range(W))
right=sum(bit(W-1,y) for y in range(W))
def neighborhood(a):
    b=a|((a&~left)>>1)|((a&~right)<<1)
    return (b|(b<<W)|(b>>W))&universe
def components(a):
    while a:
        c=a&-a
        while True:
            b=neighborhood(c)&a
            if b==c:break
            c=b
        a^=c
        yield c
connected=0
multi=0
holes=0
count=0
s=mask
while s:
    count+=1
    parts=list(components(s))
    fills=[]
    for p in parts:
        ext,*bounded=list(components(universe^p))
        assert ext&1
        assert len(list(components(neighborhood(p)&ext)))==1
        for b in bounded:
            assert len(list(components(neighborhood(p)&b)))==1
        fills.append(universe^ext)
    if len(parts)==1:
        connected+=1
        if fills[0]!=s:holes+=1
    else:multi+=1
    for i,v in enumerate(fills):
        for j,u in enumerate(fills[:i]):
            assert not (neighborhood(u)&v) or (u&v in (u,v))
    union=0
    for v in fills: union|=v
    assert len(list(components(universe^union)))==1
    s=(s-1)&mask
print(count,connected,multi,holes)
