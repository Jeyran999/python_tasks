# İstifadəçidən bir ədəd daxil edin. Əgər ədəd 5-ə bölünürsə ekrana "5-ə bölünür", əks halda "5-ə bölünmür" yazdırın.
num = int(input("Eded daxil edin: "))
if num % 5 == 0:
    print("5-e bolunur")
else:
    print("5-e bolunmur")
