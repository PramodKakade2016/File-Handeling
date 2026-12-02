import schedule
import sys
import time
import os
import shutil

border = "-"*50

def writeFile(filename , msg ):

    with open(filename , "a") as fobj:
        fobj.write(msg +"\n")

def checkvalidation(Source , Logfile):

    retStatus = True
    if not os.path.exists(Source):
        writeFile(Logfile, "source does not exist.")
        retStatus = False

        if not os.path.isdir(Source) :
            writeFile(Logfile , f"source is not Directory  \n")
            writeFile(Logfile , f"please provide absolute path  \n")
            retStatus = False

    return retStatus

def display(Source  , Logfilename ):

    ret = checkvalidation(Source , Logfilename)

    if ret:

      for foldername , subfoldername , filenames in os.walk(Source):
           for fname in  filenames:
               
               fname = os.path.join(foldername , fname)

               if os.path.getsize(fname)== 0:
                   os.remove(fname)
                   writeFile(Logfilename , f"Deleted complete for {fname} as it is zero byte ")               

    else:
        print(f"check {Logfilename} for Error")
        sys.exit(1)


def run(Source ):

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    Logfilename = "FileSize%s.log"%timestamp

    writeFile(Logfilename , f"{border}\n")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%Y-%m-%d")}")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%H-%M-%S")}")
    writeFile(Logfilename , f"{border}\n")

    display(Source , Logfilename)

    print(f"Logfile created with name {Logfilename} in present directory")

def main():

    if len(sys.argv) != 2:
        print("Usage: python script.py <filename> <Destinationname>")
        sys.exit(1)

    Source = sys.argv[1]
    schedule.every(10).seconds.do(run , Source )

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