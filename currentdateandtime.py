from datetime import date , time , datetime
#calling the today
#function of date class
today = date.today()
now = datetime.now()
print("today date is",today)
print("/nCurrent date and time is",now)
#printiing dates components
print("/ndate components",today.year,today.month,today.day)