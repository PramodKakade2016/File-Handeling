import sys 
import psutil
import time
import os
from email.message import EmailMessage
import smtplib

border = '-'*50

def Dircreator(Directoryname):

    if not os.path.exists(Directoryname):
        os.mkdir(Directoryname)

def Logwriter(file , msg):

    with open(file , "a") as fobj:
        fobj.write(msg + "\n")

##########################################################################################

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

###########################################################################################################################

def mailmsg(sender , app_password , subject , recpt_mail , body  , logfile):

    msg = EmailMessage()

    msg["From"] = sender
    msg["To"] = recpt_mail
    msg["Subject"] = subject

    msg.set_content(body)

    
    try:
        fobj = open(logfile, "rb")
        msg.add_attachment(fobj.read(), maintype="application", subtype="octet-stream", filename=logfile)
        fobj.close()
        
        smtp = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        
        smtp.login(sender, app_password)
        
        smtp.send_message(msg)

        smtp.quit()

    except FileNotFoundError:
        print(f"Error: Log file '{logfile}' was not found.")
        sys.exit(1)
    except smtplib.SMTPAuthenticationError:
        print("Error: Invalid email or app password.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: occurred while sending mail: {e}")
        sys.exit(1)
###############################################################################################################
    
def info(Directoryname , Recpt_Mail):


    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    Dircreator(Directoryname)
    filename = "Information%s.log"%timestamp
    filename = os.path.join(Directoryname , filename)
    displayInfo(filename)


    sender = "_________@gmial.com"
    subject ="Servelliance"
    body = f" attached log in mail" 
    password = 123456789
    recever = Recpt_Mail

    mailmsg(sender, password, subject ,recever,body, filename)
##################################################################################################################

def main():

    if len(sys.argv) != 3:
        print("python question2.py <Directoryname> <Receiver Mail>")  
    elif len(sys.argv) == 3:

        Directoryname = sys.argv[1]
        Recpt_Mail = sys.argv[2]

        info(Directoryname , Recpt_Mail)
    else:
        print("Invalid argument ")

if __name__ == "__main__":
    main()