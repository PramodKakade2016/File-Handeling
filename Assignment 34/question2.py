import sys 
import psutil
import time

border = '-'*50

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

def displayInfo (processname ,logfile):

    status = False
    ret = ProcessInfo()

    for info in ret:
        if processname.lower() in info.get("name" ,"").lower():
            status= True
            print(f"Found check log {logfile}")
            Logwriter(logfile , border+"\n")
            Logwriter(logfile , f"Pid :  {info.get('pid')}") 
            Logwriter(logfile , f"name :  {info.get('name')}") 
            Logwriter(logfile , f"username :  {info.get('username')}") 
            Logwriter(logfile , f"status  :  {info.get('status')}") 
            Logwriter(logfile , f"Cpu_percent   :  {info.get('cpu_percent')}") 
            Logwriter(logfile , f"memory_percent  :  {info.get('memory_percent')}") 
            Logwriter(logfile , border+"\n")
            
    if status is False:
        print("exit")

def info(processname ):

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    filename = "Information%s.log"%timestamp

    displayInfo(processname , filename)


def main():

    if len(sys.argv) != 2:
        print("python question2.py <processname>")  
    elif len(sys.argv) == 2:
        processname = sys.argv[1]
        info(processname)
    else:
        print("Invalid argument ")

if __name__ == "__main__":
    main()