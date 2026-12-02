import sys 
import psutil
import time
import os

border = '-'*50

def Dircreator(Directoryname):

    if not os.path.exists(Directoryname):
        os.mkdir(Directoryname)

def Logwriter(file , msg):

    with open(file , "a") as fobj:
        fobj.write(msg + "\n")


def ProcessInfo():

    listproc = []

    for proc in psutil.process_iter():

        info = proc.as_dict(attrs=["pid" ,"name" ,"username", "status"])
        info["cpu_percent"] = proc.cpu_percent(interval=0.1)
        info["memory_percent"] = proc.memory_percent()
        
        listproc.append(info)
    return listproc

def displayInfo (logfile):

    ret = ProcessInfo()

    for info in ret:
    
            Logwriter(logfile , border+"\n")
            Logwriter(logfile , f"Pid :  {info.get('pid')}") 
            Logwriter(logfile , f"name :  {info.get('name')}") 
            Logwriter(logfile , f"username :  {info.get('username')}") 
            Logwriter(logfile , f"status  :  {info.get('status')}") 
            Logwriter(logfile , f"Cpu_percent   :  {info.get('cpu_percent')}") 
            Logwriter(logfile , f"memory_percent  :  {info.get('memory_percent')}") 
            Logwriter(logfile , border+"\n")
    print(f"Please check log {logfile}")

def info(Directoryname):

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    Dircreator(Directoryname)
    filename = "Information%s.log"%timestamp
    filename = os.path.join(Directoryname , filename)
    displayInfo(filename)


def main():

    if len(sys.argv) != 2:
        print("python question2.py <Directoryname>")  
    elif len(sys.argv) == 2:
        Directoryname = sys.argv[1]
        info(Directoryname)
    else:
        print("Invalid argument ")

if __name__ == "__main__":
    main()