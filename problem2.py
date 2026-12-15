aziza = {"tent", "water", "blanket", "snacks", "lamp"}
dilnoza = {"water", "snacks", "cups", "tea", "rope"}
all_items=aziza|dilnoza
print(f"All items {len(all_items)}: {(" , ").join(sorted(all_items))}")
both=aziza&dilnoza
print(f"Both packed {len(both)}: {(" , ").join(sorted(both))}")
only_aziza=aziza-dilnoza
print(f"Only Aziza: {(" , ").join(sorted(only_aziza))}")
only_dilnoza=dilnoza-aziza
print(f"Only Dilnoza: {(" , ").join(sorted(only_dilnoza))}")
aziza.discard("snacks")
both=aziza&dilnoza
print(f"Both packed now: {(" , ").join(both)} ")
