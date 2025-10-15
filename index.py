contador = 0
for num in range(100, 1000):
    digito1 = int(str(num)[0])
    digito2 = int(str(num)[1])
    digito3 = int(str(num)[2])

    digito1soma = digito1 + digito3
    digito2soma = digito2 * 2
    digito3soma = digito1 + digito3

    if digito3soma >= 10:
        digito2soma += 1
        digito3soma = digito3soma % 10
    if digito2soma >= 10:
        digito1soma += 1
        digito2soma = digito2soma % 10

    numSoma = str(digito1soma) + str(digito2soma) + str(digito3soma)
    somaFinal = 0
    for i in range(len(numSoma)):
        somaFinal += int(numSoma[i])
    
    if somaFinal == 9:
        print(num)
        contador += 1

print(contador)


