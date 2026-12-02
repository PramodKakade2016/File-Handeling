import schedule
import sys
import time  
import os 
import datetime


def DirScan(Dirpath):

    print(f"Directory Scanned : {os.path.abspath(Dirpath)}")

    timeStamp = datetime.datetime.now().strftime("%Y-%m-%d %I:%M:%S")
    LogFilename = f"Directory_Count_Log.txt"\
    
    filctr = 0

    for foldername , subfoldername , filename in os.walk(Dirpath):
        for fname in filename:
            fname = os.path.join(Dirpath ,fname)
            filctr = filctr + 1

    fobj = open(LogFilename , "a")

    fobj.write(f" Total Files Scanned : {filctr}\n Date and Time of Sacnned : {datetime.datetime.now().strftime('%Y-%m-%d %I:%M:%S %p')} \n")

    fobj.close()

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