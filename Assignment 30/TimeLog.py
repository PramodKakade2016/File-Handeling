import schedule
import datetime
import time 

def TimeLog():

    file = open("Marvellous.Txt","a")

    now = datetime.datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
    file.write(str(now)+"\n")

    file.close()

def main():

    schedule.every(5).minutes.do(TimeLog)

    while True:
        schedule.run_pending()
        time.sleep(2)
if __name__=="__main__":
    main()