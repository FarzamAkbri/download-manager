import requests
import threading 
import json
class DownloadTask:
    def __init__(self, filename, url):
        self.filename = filename
        self.url = url
        self.status = 'pending'
        self.error  = None

    def download(self):
        # اینجا رو بنویس: با self.url بگیر، با self.filename ذخیره کن
        try :
             response = requests.get(self.url)
             with open (self.filename,'wb') as f:
                 f.write(response.content)
                 response.raise_for_status()
                 print(f"موفق: {self.filename}")
                 ## mangemnt succes full or not status
                 self.status = "success"
                 self.error  = None 
                 history.append({"file_name": self.filename , "url" :self.url ,"status":"success"})
                 ## خطای منطقی هنگام گرفتن ورودی های لینک برای دانلود حالت پیدا نشد فایل برای خواندن مفیده
        except requests.exceptions.RequestException as x:
            print(f"خطای لینک: {x}")
            self.status = "failed"     # وضعیت: یه کلمه
            self.error = str(x)        # دلیل: متن خود خطا
            history.append({"file_name": self.filename, "url": self.url, "status": "failed"})
        
        except OSError as error :
            print(f"I cant  acces this file or your Device is full cant do this...{error}")
            self.status = "failed"
            self.error = str(error)
            history.append({"file_name ": self.filename , "url": self.url , "status" : "failed"})
        
#----------------------------------------------------

def convert_to_json(data) :

        with open ('data_history.json' ,'w') as f:
            json.dump(data,f)

def load_json_file(filename):
    try :
        with open (filename ,'r') as f :
           data = json.load(f)
           return data
    except FileNotFoundError :
        print(f" not find file {filename}")
        return []
def task_runner (tasks): 
    thread = []
    for task in tasks :
       t = threading.Thread(target = task.download  )
       t.start()
       thread.append(t)
    for  t in thread:
        t.join()
    for checktask in tasks:
        if checktask.status == "success":
            print(f"موفق: {checktask.filename}")
        else:
            print(f"ناموفق: {checktask.filename} - {checktask.error}")
    convert_to_json(history)
#------------------------------------------------------
history = load_json_file('data_history.json')

def main_menu():
    while True:
        print("1. دانلود فایل جدید")
        print("2. نمایش تاریخچه")
        print("0. خروج")
        choice = input("گزینه رو انتخاب کن: ")

        if choice == "1":
            url = input("لینک فایل رو وارد کن: ")
            filename = input("اسم فایل مقصد رو وارد کن: ")
            task =DownloadTask(filename,url)
            task_runner([task])
            
        elif choice == "2":
            print(f"نمایش ----{load_json_file('data_history.json')}\n")
        elif choice == "0":
            print("خدافظ!")
            break
        else:
            print("گزینهٔ نامعتبر")

if __name__ == "__main__" :
    main_menu()