a,b,c=map(float,input("Enter a,b,c: ").split())
d=b**2-4*a*c
if d>=0:
    r1, r2=(-b+d*0.5)/(2*a), (-b-d*0.5)/(2*a)
    print("Roots:", r1, r2)
else:
    print("Complex Roots")
