import schedule
import sys
import time
import os 

border = "-"*50

def writeFile(filename , msg ):

    with open(filename , "a") as fobj:
        fobj.write(msg +"\n")

def checkvalidation(file , Logfile):

    retStatus = True
    if not os.path.exists(file):
        writeFile(Logfile, "File does not exist.")
        retStatus = False

    if os.path.getsize(file) == 0:
        writeFile(Logfile , f"Size of file is 0 bytes \n")
        writeFile(Logfile , f"File is Empty \n")
        retStatus = False

    if not os.access(file , os.R_OK) :
        writeFile(Logfile , f"you do not have Access \n")
        writeFile(Logfile , f"Access denied \n")
        retStatus = False

    try:
        with open(file , "r"):
            pass
    except Exception as e:
        print(e)
        retStatus = False 

    return retStatus

def display(file , Logfilename ):

    ret = checkvalidation(file , Logfilename)
    if ret:

        with open(file) as fobj:
            writeFile(Logfilename ,f"{fobj.read()}")
            writeFile(Logfilename ,f"Success")
    else:
        print(f"check {Logfilename} for Error")
        sys.exit(1)


def run(file):

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    Logfilename = "FileSize%s.log"%timestamp

    writeFile(Logfilename , f"{border}\n")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%Y-%m-%d")}")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%H-%M-%S")}")
    writeFile(Logfilename , f"{border}\n")

    display(file, Logfilename)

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
            print(e)
            sys.exit(1)
    

if __name__=="__main__":
    main()