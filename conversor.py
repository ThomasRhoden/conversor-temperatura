print("Conversor de Temperatura")
select = input("Escolha a conversão: \n1 - Celsius para Fahrenheit\n2 - Fahrenheit para Celsius\n3 - Celsius para Kelvin\n4 - Kelvin para Celsius\n")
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