def get_name(laptop):
    return laptop["name"].lower()

def get_price(laptop):
    return laptop["price"]

def get_ram(laptop):
    return laptop["ram"]


#sample = {"name": "MacBook", "ram": 8, "price": 1100}
#assert get_ram(sample) == 8
#assert get_name(sample) == "macbook"
#assert get_price(sample) == 1100



laptops = [
    {"name": "thinkPad", "ram": 16, "price": 950},
    {"name": "MacBook", "ram": 8, "price": 1100},
    {"name": "acer Swift", "ram": 16, "price": 720},
    {"name": "Dell XPS", "ram": 32, "price": 1450},
    {"name": "asus Vivo", "ram": 8, "price": 650},
]


by_name=sorted(laptops, key=get_name)
print("By name:")
for rank, laptop in enumerate(by_name, start=1):
    print(f"{rank}. {laptop["name"]}")



by_price=sorted(laptops, key=get_price)
print("By price:")
for rank, laptop in enumerate(by_price, start=1):
    print(f"{rank}. {laptop["name"]} - ${laptop["price"]}")


by_ram=sorted(laptops, key=get_ram, reverse=True)
print("By RAM:")
for rank, laptop in enumerate(by_ram, start=1):
    print(f"{rank}. {laptop["name"]} - {laptop["ram"]} GB")



print(f"First in original list: {laptops[0]["name"]}")












