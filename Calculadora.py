while True:
 n1 = float(input("Digite o Primeiro Numero: "))
 n2 = float(input("Digite o Segundo Numero: "))
 Operacao = input("Digite a  operação desejada: ")

 match Operacao:
    case "+":
        res  = n1 + n2
    case "-":
        res = n1 - n2
    case "*":
        res = n1 * n2
    case  "/":
        res = n1 / n2
    case "**":
        res = n1 ** n2
    case "//":
        res = n1 // n2

 print (f"O resultado igual a {res}")