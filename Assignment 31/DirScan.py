import schedule
import sys
import time  
import os 
import datetime


def DirScan(Dirpath):

    print(f"Directory Scanned : {os.path.abspath(Dirpath)}")

    filctr = 0
    subctr = 0

    for foldername , subfoldername , filename in os.walk(Dirpath):

        for sub in subfoldername:
            subctr = subctr + 1

        for fname in filename:
            filctr = filctr + 1

    print(f"Total Files Scanned : {filctr}")
    print(f"Total Subdir Scanned : {subctr}")
    print(f"Date and Time of Sacnned : {datetime.datetime.now().strftime('%Y-%m-%d %I:%M:%S %p')}")
    

def main():

    if (len(sys.argv) == 2 ) :
        Dirpath = sys.argv[1]

    else:
        print("Invalid Input")
        print("Input 1 : Message to display and time")

        sys.exit(1)

    
    schedule.every(5).seconds.do(DirScan , Dirpath)

    while True:

        schedule.run_pending()
        time.sleep(2)
   

if __name__ =="__main__":
    main()