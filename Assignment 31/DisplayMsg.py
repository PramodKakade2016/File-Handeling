import schedule
import sys
import time  

def DisplayMessage(message):

    print(message)

def main():

    if (len(sys.argv) == 2 ) :
        message = sys.argv[1]

    else:
        print("Invalid Input")
        print("Input 1 : Message to display and time")

        sys.exit(1)

    
    schedule.every(5).seconds.do(DisplayMessage , message )

    while True:

        schedule.run_pending()
        time.sleep(2)
   

if __name__ =="__main__":
    main()