# Sadə kalkulyator yaradın. İstifadəçi 2 ədəd və əməliyyat (+, -, *, /) daxil etsin. Nəticəni ekrana çıxarın.
num1 = int(input("Birinci ededi daxil edin: "))
num2 = int(input("Ikinci ededi daxil edin: "))
operation = input("Istediyiniz riyazi emeliyyati daxil edin (+, -, *, /): ")

if operation == "+":
    print("Netice:", num1 + num2)
elif operation == "-":
    print("Netice:", num1 - num2)
elif operation == "*":
    print("Netice:", num1 * num2)
elif operation == "/":
    if num2 != 0:
        print("Netice:", num1 / num2)
    else:
        print("0-a bolmek olmaz!")
else:
    print("Yanlis emeliyyat daxil etdiniz!")
