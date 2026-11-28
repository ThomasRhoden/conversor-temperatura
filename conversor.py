print("Conversor de Temperatura")
select = input("Escolha a conversão: \n1 - Celsius para Fahrenheit\n2 - Fahrenheit para Celsius\n")
if select == "1":
    C = int(input("Digite o valor em Celsius: "))

    F = (C * 9 / 5) + 32

    print(C,"Celsius é igual a",F,"Fahrenheit")
elif select == "2":
    F = int(input("Digite o valor em Fahrenheit: "))

    C = ((F - 32) * 5) / 9

    print(F,"Fahrenheit é igual a",C,"Celsius")
