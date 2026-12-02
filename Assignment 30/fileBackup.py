import schedule
import datetime
import shutil
import sys
import os 
import time

def fileBackup(source , destinationPath):

    bakuptime = datetime.datetime.now()
    filetime = bakuptime.strftime("%Y-%m-%d %I:%M:%S")
    filetime = filetime.replace(":" ,"_")
    
    if os.path.isfile(source):

        filename = os.path.basename(source)      # demo.txt

        name, ext = os.path.splitext(filename)   # name = demo, ext = .txt

        backup_filename = f"{name}_{filetime}{ext}"

        backup_path = os.path.join(destinationPath, backup_filename)

        shutil.copy2(source, backup_path)
        print("Backup Completed:", backup_filename)


    elif os.path.isdir(source):
        for foldername, subfolders, filenames in os.walk(source):
            for fname in filenames:
                filename = os.path.join(foldername, fname)

                name, ext = os.path.splitext(fname)
                backup_filename = f"{name}_{filetime}{ext}"

                backup_path = os.path.join(destinationPath, backup_filename)

                shutil.copy2(filename, backup_path)
                print("Backup Completed:", backup_filename)


    else: 
        print("Invalid source")

    bkplog = open("backup_log.txt","a")
    bkplog.write(f"Bakcup completed Successfully At {bakuptime.strftime('%Y-%m-%d %I:%M:%S %p')} \n")

    bkplog.close()


def main():

    source =  sys.argv[1]
    destinationPath = sys.argv[2]

    schedule.every(1).hour.do(fileBackup , source ,destinationPath)

    while True:

        schedule.run_pending()
        time.sleep(30)
if __name__=="__main__":
    main()
