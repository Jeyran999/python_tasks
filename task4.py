# İstifadəçidən N ədəd daxil edin. 1-dən N-ə qədər bütün ədədlərin cəmini tapın.
n = int(input("Ededi daxil edin: "))
sum = 0

# Eger n daxildirse:
for i in range(1, n+1):
    sum = sum + i
print(sum)

# Eger n daxil deyilse:
for i in range(1, n):
    sum = sum + i
print(sum)