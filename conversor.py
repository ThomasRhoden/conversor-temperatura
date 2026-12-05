print("Conversor de Temperatura")
select = input("Escolha a conversão: \n1 - Celsius para Fahrenheit\n2 - Fahrenheit para Celsius\n3 - Celsius para Kelvin\n4 - Kelvin para Celsius\n5 - Fahrenheit para Kelvin\n6 - Kelvin para Fahrenheit\n7 - Celsius para Rømer\n8 - Rømer para Celsius\n9 - Celsius para Newton\n10 - Newton para Celsius\n11 - Celsius para Delisle\n12 - Delisle para Celsius\n13 - Celius para Réaumur\n14 - Réaumur para Celsius\n15 - Celsius para Rankine\n16 - Rankine para Celsius\n")
if select == "1":
    C = float(input("Digite o valor em Celsius: "))

    F = (C * 9 / 5) + 32

    print(C,"Celsius é igual a",F,"Fahrenheit")
elif select == "2":
    F = float(input("Digite o valor em Fahrenheit: "))

    C = ((F - 32) * 5) / 9

    print(F,"Fahrenheit é igual a",C,"Celsius")
elif select == "3":
    C = float(input("Digite o valor em Celsius: "))

    K = C + 273.15

    print(C,"Celsius é igual a",K,"Kelvin")
elif select == "4":
    K = float(input("Digite o valor em Kelvin: "))

    C = K - 273.15

    print(K,"Kelvin é igual a",C,"Celsius")
elif select == "5":
    F = float(input("Digite o valor em Fahrenheit: "))

    K = ((F - 32) * 5 / 9) + 273.15

    print(F,"Fahrenheit é igual a",K,"Kelvin")
elif select == "6":
    K = float(input("Digite o valor em Kelvin: "))

    F = ((K - 273.15) * 9 / 5) + 32

    print(K,"Kelvin é igual a",F,"Fahrenheit")
elif select == "7":
    C = float(input("Digite o valor em Celsius: "))

    R = (C * 21 / 40) + 7.5

    print(C,"Celsius é igual a",R,"Rømer")
elif select == "8":
    R = float(input("Digite o valor em Rømer: "))

    C = (R - 7.5) * 40 / 21

    print(R,"Rømer é igual a",C,"Celsius")
elif select == "9":
    C = float(input("Digite o valor em Celsius: "))

    N = C * 33 / 100

    print(C,"Celsius é igual a",N,"Newton")
elif select == "10":
    N = float(input("Digite o valor em Newton: "))

    C = N * (100 / 33)

    print(N,"Newton é igual a",C,"Celsius")
elif select == "11":
    C = float(input("Digite o valor em Celsius: "))

    D = (100 - C) * 1.5

    print(C,"Celsius é igual a",D,"Delisle")
elif select == "12":
    D = float(input("Digite o valor em Delisle: "))

    C = 100 - (D * 2/3)

    print(D,"Delisle é igual a",C,"Celsius")
elif select == "13":
    C = float(input("Digite o valor em Celsius: "))

    Re = C * 0.8

    print(C,"Celsius é igual a",Re,"Réaumur")
elif select == "14":
    Re = float(input("Digite o valor em Réaumur: "))

    C = Re * 1.25

    print(Re,"Réaumur é igual a",C,"Celsius")
elif select == "15":
    C = float(input("Digite o valor em Celsius: "))

    Ra = (C * 9 / 5) + 491.67

    print(C,"Celsius é igual a",Ra,"Rankine")
elif select == "16":
    Ra = float(input("Digite o valor em Rankine: "))

    C = (Ra - 491.67) * 5 / 9

    print(Ra,"Rankine é igual a",C,"Celsius")