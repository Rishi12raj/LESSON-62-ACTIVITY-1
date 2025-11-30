def equilibrium(a):
    leftsidesum=0
    rightsidesum=0
    asize=len(a)

    for i in range(asize):
        leftsidesum=0
        rightsidesum=0

        for j in range(i):
            leftsidesum+=a[j]

        for j in range(i+1,asize):
            rightsidesum+=a[j]

        if leftsidesum==rightsidesum:
            print("index = ",i)
            print("element = ",a[i])
    return -1

a=[4,5,-7,0,7,2]
equilibrium(a)        

        

