flavours = ["vanilla", "chocolate", "strawberry", "mango"]
scoops = [18, 25, 12, 15]
total_money=0
for flavour, scoop in zip(flavours, scoops):
    
    money=scoop*8000
    total_money=total_money+money
    print(f"{flavour}: {scoop} scoops = {scoop*8000} soum")
print(total_money)

sales = dict(zip(flavours, scoops))
print(sales)
print(f"Chocolate scoops: {sales["chocolate"]}")