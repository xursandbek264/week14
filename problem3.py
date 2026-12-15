speakers = ["Jasur", "Malika", "Bekzod", "Zarina", "Otabek"]
for number, name in enumerate(speakers, start=1):
    print(f"{number}. {name}")
    
name=input("Student name: ")
found=False
for number, speaker in enumerate(speakers):
    if name==speaker:
        print(f"{name} is speaker {number+1}")
        print(f"Students before {name}: {number}.")
        found=True
if found==False:
    print(f"{name} is not in the schedule.")
    
    
    
    
