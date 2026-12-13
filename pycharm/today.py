import datetime
import time

today = datetime.datetime.today()
curr_time = today.strftime("%Y:%M:%D  %H:%M:%S")
print(f"\r The current time and date is{curr_time}")
time.sleep(1)