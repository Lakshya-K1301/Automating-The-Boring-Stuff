import random,sys,time
WIDTH = 70     #setting the width of the matrix
try:
    columns = [0]*WIDTH  #creating a list of zeros with length equal to WIDTH
    while True:          #main loop
        for i in range(WIDTH):  #a loop including all the columns 
            if random.random()<0.02:   #setting up a 2% chance of a matrix rain drop appearing
                columns[i]=random.randint(4,14)  # rain length is random between 4 and 14
            if columns[i] == 0:   # if on i place of the list is 0 then print it'll be blank
                print(" ",end="")
            else:
                print(random.choice([0,1]),end="") # 2% chance of printing 0 or 1
                columns[i]-=1 #will do it until the length of the rain is 0
        print()
        time.sleep(0.1)
except KeyboardInterrupt:
    sys.exit()
