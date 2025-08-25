#  İstifadəçidən 3 ədəd daxil edin və onların ən böyüyünü tapın.

# I usul
num1 = int(input("Birinci ededi daxil edin: "))
num2 = int(input("Ikinci ededi daxil edin: "))
num3 = int(input("Ucuncu ededi daxil edin: "))
numbers = [num1, num2, num3]
print(max(numbers))


# II usul
num1 = int(input("Birinci ededi daxil edin: "))
num2 = int(input("Ikinci ededi daxil edin: "))
num3 = int(input("Ucuncu ededi daxil edin: "))
max_num = num1
if max_num < num2:
    max_num = num2
if max_num < num3:
    max_num = num3
print(max_num)
