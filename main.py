import random



MAX_LINES = 3
MAX_APOSTA = 1000
MIN_APOSTA = 1

LINHAS = 3
COLUNAS = 3

simbolos = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}


simbolos_valor = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}


def check_vitoria(colunas, linhas, aposta, linhas_apostadas):
    vencedor = 0
    vencedor_linhas = []
    for linha in range(linhas):
        simbolo = colunas[0][linha]
        for coluna in colunas:
            if coluna[linha] != simbolo:
                break
        else:
            vencedor += simbolos_valor[simbolo] * aposta
            vencedor_linhas.append(linha + 1)
    return vencedor, vencedor_linhas



def gerar_slot_machine(colunas, linhas, simbolos):
    todos_simbolos = []
    for simbolo, quantidade in simbolos.items():
        for _ in range(quantidade):
            todos_simbolos.append(simbolo)

    todas_colunas = []
    for col in range(colunas):
        coluna = []
        simbolo_atual = todos_simbolos[:]
        for row in range(linhas):
            valor = random.choice(simbolo_atual)
            simbolo_atual.remove(valor)
            coluna.append(valor)
        todas_colunas.append(coluna)

    return todas_colunas

def print_slot_machine(colunas):
    for row in range(len(colunas[0])):
        for i, coluna in enumerate(colunas):
            if i != len(colunas) - 1:
                print(coluna[row], end=" | ")
            else:
                print(coluna[row], end=" | ")

        print()


#coleta o valor de entrada pra ter o depósito 
def deposito():
    while True:
        quantia = input("Digite o valor do depósito: R$ ")
        if quantia.isdigit():
            quantia = int(quantia)
            if quantia > 0:
                break
            else:
                print("O valor do depósito deve ser maior que zero.")
        else:
            print("Por favor, insira um valor numérico válido.")
    return quantia       


def pegar_numero_de_linhas():    
    while True:
        linhas = input(f"Digite o número de linhas para apostar (1-{MAX_LINES}): ")
        if linhas.isdigit():
            linhas = int(linhas)
            if 1 <= linhas <= MAX_LINES:
                break
            else:
                print(f"O número de linhas deve estar entre 1 e {MAX_LINES}.")
        else:
            print("Por favor, insira um valor numérico válido.")
    return linhas


def pegar_valor_aposta():
    while True:
        quantia = input("Quanto gostaria de apostar em cada linha? R$ ")
        if quantia.isdigit():
            quantia = int(quantia)
            if MIN_APOSTA <= quantia <= MAX_APOSTA:
                break
            else:
                print(f"O valor da aposta deve estar entre R$ {MIN_APOSTA} e R$ {MAX_APOSTA}.")
        else:
            print("Por favor, insira um valor numérico válido.")
    return quantia


def tigrinho(balanco):
    linhas = pegar_numero_de_linhas()
    print(balanco, linhas)
    while True:
        aposta = pegar_valor_aposta()
        total_aposta = aposta * linhas
        if total_aposta > balanco:
            print(f"Você não tem saldo suficiente para essa aposta. Seu saldo atual é R$ {balanco}.")
        else:
            break


    total_aposta = aposta * linhas
    print(f"Você está apostando R$ {aposta} em {linhas} linhas. Total da aposta é de R$ {total_aposta}."
        )

    slots = gerar_slot_machine(COLUNAS, LINHAS, simbolos)
    print_slot_machine(slots)
    vencedor, vencedor_linha = check_vitoria(slots, LINHAS, aposta, linhas)
    print(f"Você ganhou R$ {vencedor}.")
    print(f"Você ganhou nas linhas: ", *vencedor_linha)
    return vencedor - total_aposta

def main():
    balanco = deposito()
    while True:
        print(f"Seu saldo atual é R$ {balanco}.")
        resposta = input("Pressione Enter para girar (q para sair).")
        if resposta == "q":
            break   
        balanco += tigrinho(balanco)

    print(f"Obrigado por jogar! Você saiu com R$ {balanco}.")
main() 

