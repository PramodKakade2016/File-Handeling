import schedule
import datetime
import time

def Lunch():
    
    lb = datetime.datetime.now().strftime("%I:%M %p")

    print("Lunch Time : " , lb)

def wrap():
    
    lb = datetime.datetime.now().strftime("%I:%M %p")

    print("Wrap Up Work Time is  : " , lb)

def main():

    schedule.every().day.at("13:00").do(Lunch)
    schedule.every().day.at("18:00").do(wrap)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__=="__main__":
    main()