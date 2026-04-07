# compound interest calculator

principle = 0
rate = 0
time = 0

while principle <= 0 :
    principle = float(input("Enter Principal Value: "))
    if principle <= 0:
        print("Principal can't be 0")

while rate <= 0 :
    rate = float(input("Enter annual Rate in decimal form: "))
    if rate <= 0:
        print("Rate can't be 0")

while time <= 0 :
    time = float(input("Enter Time in years: "))
    if time <= 0:
        print("Time can't be 0")

endingWealth = principle * pow((1 + rate),time)
print(f"With an inital investment of ${principle:,.2f}, at a rate of {rate * 100}%, over {time} years: you would have ${endingWealth:,.2f}")