import sys,time
spike = 1
spike_line = True
try:
    while True:
        print("-" * (spike*spike)) #could be turned into a state machine if you just replace (spike*spike) with a single spike
        time.sleep(0.1)
        if spike_line:
            spike += 1
            if spike == 10:
                spike_line = False
        else:
            spike -= 1
            if spike == 1:
                spike_line = True
except KeyboardInterrupt:
    sys.exit()
            
