#simple clock
import time

timee = (input("how much time do you want"))
try:
    time.sleep(float(timee))
except ValueError:
    print('something went wrong please try again')
