import schedule
import sys
import time
import os 

border = "-"*50

def writeFile(filename , msg ):

    with open(filename , "a") as fobj:
        fobj.write(msg +"\n")

def checksize(file , Logfile):

    if not os.path.exists(file):
        writeFile(Logfile, "File does not exist.")
        return
    
    filepath = os.path.abspath(file)
    size = os.path.getsize(file)

    writeFile(Logfile , f"{border}\n")
    writeFile(Logfile , f"Path of file is {filepath}\n")
    writeFile(Logfile , f"Size of file is {size} bytes \n")
    writeFile(Logfile , f"{border}\n")


def run(file):

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    Logfilename = "FileSize%s.log"%timestamp

    writeFile(Logfilename , f"{border}\n")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%Y-%m-%d")}")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%H-%M-%S")}")
    writeFile(Logfilename , f"{border}\n")

    checksize(file , Logfilename)

    print(f"Logfile created with name {Logfilename} in present directory")

def main():

    if len(sys.argv) != 2:
        print("Usage: python script.py <filename>")
        sys.exit(1)

    file = sys.argv[1]
    schedule.every(10).seconds.do(run , file)

    while True:
        try:
            schedule.run_pending()
            time.sleep(1)
        except KeyboardInterrupt as K:
            sys.exit(1)
        except Exception as e:
            sys.exit(0)
    

if __name__=="__main__":
    main()