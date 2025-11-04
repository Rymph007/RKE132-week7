import datetime

now=datetime.datetime.now()

print(now)

print(now.year) #kuvab aasta
print(now.month) #kuvab kuu(1-12)
print(now.day) #kuvab päeva(1-31)
print(now.hour) #kuvab tunni(0-23)

weekday=now.strftime("%A")
print(weekday)

