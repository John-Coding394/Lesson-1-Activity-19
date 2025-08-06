hp = int(input("How much does the hotel cost per day"))
hd = int(input("How many days are you staying in the hotel"))
thp = hp * hd
pc = int(input("How much did the plane ride cost"))
cc = int(input("How much does the vehichle you are renting cost per day"))
cd = int(input("How many days did you rent that vehichle for"))
tcc = cc * cd
tc = thp + pc + tcc
print("You paid ", thp," for the hotel and ", pc ," for the plane ride and ",tcc," for the car")
print("This means you have spent", tc,"$ on this trip")