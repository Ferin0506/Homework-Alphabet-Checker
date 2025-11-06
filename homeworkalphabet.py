

ferin= str(input("Please enter a single character:"))

if len(ferin) !=1:
    print(ferin, "is not a single character")

elif ferin.isalpha(): 
    print({ferin},"is an alphabet")

elif ferin.isdigit():
    print(ferin,"is a digit, not alphabet")

else:
    print({ferin},"is a special character") 