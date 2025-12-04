def pf(n):
    print(f"The factors of {n} are:")
    for i in range(1,(n//2)+1):
        if n%i==0:
            print(i)
    print(n)
n=int(input("Enter number:"))
pf(n)