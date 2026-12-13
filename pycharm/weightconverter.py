weight = float(input('Enter your weight:'))
unit = input("Enter either L(bs) or K(g):")

if unit.upper() == "L":
    converted_weight = weight * 0.45
    print(f"your weight is {converted_weight} kilos")
else :
    converted_weight = weight//0.45
    print(f"your weight is {converted_weight} pounds")
while weight > 60:
    print("YOU ARE WELL WEIGHTED")
    break