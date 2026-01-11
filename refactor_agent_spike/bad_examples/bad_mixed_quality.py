def process(items):
    out=[]
    total=0
    for i in items:
        if type(i)==int:
            total+=i
            out.append(i*2)
    return out,total
