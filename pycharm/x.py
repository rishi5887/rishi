import time
while True:

    current_time = time.strftime("%H:%M:%S")
    print(f"\rThe current time is:{current_time}",end='')

    time.sleep(1)
