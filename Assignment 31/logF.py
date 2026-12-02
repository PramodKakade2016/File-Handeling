import schedule
import time  
import datetime


def LogCreatrion():

    bakuptime = datetime.datetime.now().strftime("%Y-%m-%d %I:%M:%S")
    filetime = f"MarvellellousLog_{bakuptime}"
    filetime = filetime.replace(":" ,"_")
    filetime = filetime.replace("-" ,"_")

    fobj = open(filetime , "w")

    fobj.write(f"Creation Time: {bakuptime}")

def main():

    schedule.every(5).seconds.do(LogCreatrion)

    while True:

        schedule.run_pending()
        time.sleep(2)
   

if __name__ =="__main__":
    main()