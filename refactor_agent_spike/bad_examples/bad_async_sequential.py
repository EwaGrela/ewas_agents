async def fetch_all():
    a=await fetch_a()
    b=await fetch_b()
    c=await fetch_c()
    return a,b,c
