# İstifadəçidən bir ədəd alın və faktorialını hesablayın
num = int(input("Ededi daxil edin: "))
p = 1

# I usul
for i in range(1, num+1):
    p = p * i
print(p)

# II usul
num = int(input("Ededi daxil edin: "))
p = 1
i = 1
while num >= i:
    p = p * i
    i = i + 1
print(p)
    