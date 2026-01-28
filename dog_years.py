hoomanYears = float(input("enter your dog's age in human years: "))
dogYearBelowThree = 10.5
dogYearAboveTwo = 4.0
convertedYears = 0.0

while (hoomanYears < 0 or hoomanYears == 0):
    hoomanYears = float(input("please enter a valid age in human years: "))

for dogYears in range(1, round(hoomanYears)+1):
    if dogYears <= 2:
        convertedYears += dogYearBelowThree
    else:
        convertedYears += dogYearAboveTwo

if (convertedYears > 1):
    print("your dog's actual age is", round(convertedYears, 2), "years old")
else:
    print("your dog's actual age is below", round(dogYearBelowThree, 2), "years old")