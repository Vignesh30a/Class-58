n=int(input("Input number:"))
r=0
t=n
while t!=0:
    d=t%10
    r+=d**3
    t=t//10
print(f"Resultant number is {r}.")
if n==r:
    print(f"{n} is an armstrong number")
else:
    print(f"{n} is not an armstrong number")