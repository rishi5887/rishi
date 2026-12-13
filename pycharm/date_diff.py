from datetime import datetime
date1 = input("Enter the first date(DD/MM/YYYY):")
date2 = input("Enter the second date(DD/MM/YYYY):")

date1 = datetime.strptime(date1,"%d/%m/%Y")
date2 = datetime.strptime(date2,"%d/%m/%Y")

days_diff = date2 - date1
print(f"The difference between {date1} and {date2} is :",days_diff)