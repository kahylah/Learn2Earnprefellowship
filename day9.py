duration = int(input("How long did you take in minutes: "))
print(duration / 60, "hours")

#if the user enters non-numeric text such as ninety, Python raises a ValueError because int() cannot convert that text into an integer 