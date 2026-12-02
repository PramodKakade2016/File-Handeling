import schedule
import sys
import time  

def Display(msg):

    print(msg)

def main():

    if (len(sys.argv) == 3 and int(sys.argv[2]) > 0) :
        msg = sys.argv[1]
        timeinterval = int(sys.argv[2])

    else:
        print("Invalid Input")
        print("Input 1 : Message to display and time")
        print("Input 2 : timeinterval in greater than 0")

        sys.exit(1)

    
    schedule.every(timeinterval).seconds.do(Display , msg )

    while True:

        schedule.run_pending()
        time.sleep(2)
   

if __name__ =="__main__":
    main()