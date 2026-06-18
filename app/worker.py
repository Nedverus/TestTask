import threading
import multiprocessing
import time

def thread_job():
    for i in range(3):
        print(f"[thread] step {i}")
        time.sleep(1)

def process_job():
    print("[process] heavy computation start")
    time.sleep(2)
    print("[process] done")

if __name__ == "__main__":
    t = threading.Thread(target=thread_job)
    t.start()

    p = multiprocessing.Process(target=process_job)
    p.start()

    t.join()
    p.join()
