def somar(a, b):
    return a+b

def subtrair(a, b):
    return a-b

def multiplicar(a, b):
    return a*b

def dividir(a, b):
    if b == 0:
        return "Erro. Não existe divisão por 0."
    else:
        return a/b



while True:
    def calculadora():
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("0 - Sair")


        while True:
            try: 
                escolha = int(input("Digite a opção desejada: "))
                if escolha > 4 or escolha < 0:
                    print("Opção inválida.")

                elif escolha == 0:
                    break
                    
                else:
                    break

            except ValueError:
                print("Entrada inválida.")
        
    
        while True:

            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
                break
            except ValueError:
                print("Digite números válidos.")
        
        resultado = None
        match escolha:
            case 1:
                resultado = somar(num1, num2)
            case 2:
                resultado = subtrair(num1, num2)
            case 3:
                resultado = multiplicar(num1, num2)
            case 4:
                resultado = dividir(num1, num2)
            
                
            
        print(f"O resultado é: {resultado}")
            



calculadora()