for i in range(2, 101):
    for j in range(2, i):
        for k in range(j, i):
            for m in range(k, i):
                # if(i**3 == ((j**3) + (k**3) + (m**3))):
                if((i*i*i) == ((j*j*j) + (k*k*k) + (m*m*m))):
                    print("Cube = {0}, Triple = ({1},{2},{3})".format(i, j, k, m))