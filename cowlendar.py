from math import sqrt, ceil


#Input months, days
months = int(input())
days = [int(x) for x in input().strip().split()]

#Removes repetitive days
i = 0
while i < months:
    days1 = days.copy()
    days1.pop(i)
    if days[i] in days1:
        days.pop(i)
        months -= 1
    else:
        i += 1

#Finds max amount of weeks possible
maxWeeks = min(days)//4

#Generates a list of the difference between every day and every other day
dayDifference = []
for i in range(months - 1):
    for j in range(i + 1,months):
        dayDifference.append(abs(days[i] - days[j]))

#Just sum variable
s = sum(range(maxWeeks + 1))
if len(dayDifference) <= 3:
    print(s)
    exit()

for weekLen in range(4, maxWeeks + 1):
    x = 0
    for num in dayDifference:
        if num % weekLen == 0:
            x += 1
    sameDays = ceil(sqrt(x*2))
    #print(f"For {weekLen}, sameDays = {sameDays}")
    if sameDays < months - 2:
        s -= weekLen

'''
print(f"Months: {months}")
print(f"Days: {days}")
print(f"maxWeeks: {maxWeeks}")
print(f"dayDifference: {dayDifference}")
print(f"Sum: {s}")
'''

print(s)
