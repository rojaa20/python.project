import threading 
import time 
 
receptionect = threading.Semaphore(1)
def enter_examnitaionRoom(n):
    print (f"patient {n} is wating for doctor ")
    receptionect.acquire()
    print(f"patient {n} in the examinationRoom") 
    time.sleep(2)
    print(f"patient {n} is out from examinationRoom")
    receptionect.release()


patients=[]
for i in range(10):
    patient= threading.Thread(target=enter_examnitaionRoom,args=(i,))
    patients.append(patient)
    patient.start()