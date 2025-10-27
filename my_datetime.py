import datetime

now = datetime.datetime.now()
print(now.year) # kuvab praeguse aasta 2025
print(now.month) # kuvab praeguse kuu numbri (1-12)
print(now.day) # kuvab praeguse päeva numbri (1-31)
print(now.hour) # kuvab praeguse tunni (0-23)
print(now.minute) # kuvab praeguse minuti   (0-59)  
print(now.second) # kuvab praeguse sekundi  (0-59)

weekday = now.strftime("%A")
print(weekday) # kuvab praeguse nädala päeva nime (näiteks "Monday")
