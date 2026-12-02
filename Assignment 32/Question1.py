import schedule
import sys
import time

border = "-"*50

def writeFile(filename , msg ):

    with open(filename , "a") as fobj:
        fobj.write(msg +"\n")

def run():

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    filename = "file%s.txt"%timestamp

    writeFile(filename , f"{border}\n")
    writeFile(filename , f"creation Date is : {time.strftime("%Y-%m-%d")}")
    writeFile(filename , f"creation Date is : {time.strftime("%H-%M-%S")}")
    writeFile(filename , f"{border}\n")

    writeFile(filename , f"{border}\n")
    writeFile(filename , f"{filename}\n")
    writeFile(filename , f"{border}\n")

    writeFile(filename , f"{border}\n")
    writeFile(filename , f"End Date is : {time.strftime("%Y-%m-%d")}")
    writeFile(filename , f"End Date is : {time.strftime("%H-%M-%S")}")
    writeFile(filename , f"{border}\n")

def main():

    schedule.every(10).seconds.do(run)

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