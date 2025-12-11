import threading 
import time 
resource_1 = threading.Lock()
resource_2 = threading.Lock()
def thread_1():
    with resource_1:
        print(threading.current_thread().name," Acquir res 1 " )
        time.sleep(2)
        print (threading.current_thread().name, " Wating for res 2",)
    with resource_2:
         print (threading.current_thread().name ," Acquir res 2")

def thread_2():
    with resource_2:
       print(threading.current_thread().name ," Acquir res 2 ")
       time.sleep(2)
       print (threading.current_thread().name, " Wating for res 1")
       with resource_1:
           print (threading.current_thread().name ," Acquir res 1")
 
a= threading.Thread(target=thread_1,name="Thread_1")
b= threading.Thread(target=thread_2,name="Thread_2")
a.start()
b.start()