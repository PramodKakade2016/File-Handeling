import schedule
import sys
import time
import os
import shutil

border = "-"*50

def writeFile(filename , msg ):

    with open(filename , "a") as fobj:
        fobj.write(msg +"\n")

def checkvalidation(Source , Destination , Logfile):

    retStatus = True
    if not os.path.exists(Source):
        writeFile(Logfile, "source does not exist.")
        retStatus = False

        if not os.path.isdir(Source) :
            writeFile(Logfile , f"source is not Directory  \n")
            writeFile(Logfile , f"please provide absolute path  \n")
            retStatus = False

    if not os.path.exists(Destination):
        writeFile(Logfile, "Destination does not exist.")
        retStatus = False

        if not os.path.isdir(Destination) :
            writeFile(Logfile , f"Destination is not Directory  \n")
            writeFile(Logfile , f"please provide absolute path  \n")
            retStatus = False

    return retStatus

def display(Source , Destination  , Logfilename ):

    ret = checkvalidation(Source , Destination , Logfilename)

    if ret:

      for foldername , subfoldername , filenames in os.walk(Source):
           for fname in  filenames:
               fname = os.path.join(foldername , fname)
               if os.path.isfile(fname) and fname.endswith (".txt"):
                   shutil.copy2(fname , Destination)
                   writeFile(Logfilename , f"copied complete for {fname} in destination")
                   

    else:
        print(f"check {Logfilename} for Error")
        sys.exit(1)


def run(Source , Destination):

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    Logfilename = "FileSize%s.log"%timestamp

    writeFile(Logfilename , f"{border}\n")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%Y-%m-%d")}")
    writeFile(Logfilename , f"creation Date is : {time.strftime("%H-%M-%S")}")
    writeFile(Logfilename , f"{border}\n")

    display(Source , Destination , Logfilename)

    print(f"Logfile created with name {Logfilename} in present directory")

def main():

    if len(sys.argv) != 3:
        print("Usage: python script.py <filename> <Destinationname>")
        sys.exit(1)

    Source = sys.argv[1]
    Destination = sys.argv[2]
    schedule.every(10).seconds.do(run , Source , Destination)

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