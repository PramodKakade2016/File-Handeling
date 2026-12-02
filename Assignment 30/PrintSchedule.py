import schedule
import datetime
import time

def Display():
    print("Jay Ganesh...")
    
    def D1():
        print(f"Current Date time is : {datetime.datetime.now()}")

    return D1    
def coding():

    print("Coding Kar...")

def Namaskar():

    print("Nameskar...")

def main():

    d1 = Display()
    schedule.every(2).seconds.do(Display)
    
    schedule.every(1).minute.do(d1)
    schedule.every(30).minutes.do(coding)
    
    schedule.every().day.at("09:00").do(Namaskar)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ =="__main__":
    main()


