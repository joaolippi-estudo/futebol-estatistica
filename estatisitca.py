def obter_int_input(mensagem, minimo=None, maximo=None):
    while True:
        try:
            valor = int(input(mensagem))
            if (minimo is not None and valor < minimo) or (maximo is not None and valor > maximo):
                print(f"Por favor, insira um número entre {minimo} e {maximo}.")
                continue
            return valor
        except ValueError:
            print("Por favor, insira um número válido.")

def obter_str_input(mensagem, opcoes_validas):
    opcoes_validas_str = "/".join(opcoes_validas)
    while True:
        valor = input(mensagem).strip().lower()
        if valor in opcoes_validas:
            return valor
        else:
            print(f"Por favor, insira uma opção válida: {opcoes_validas_str}.")

def calcular_chance_vitoria(vitorias_mirassol, resultado_primeiro_turno, mando, mirassol_posicao, adversario_posicao, derrotas_adversario):
    chance = 0
    chance += vitorias_mirassol * 15

    if resultado_primeiro_turno == "vitoria":
        chance += 25
    elif resultado_primeiro_turno == "empate":
        chance += 10

    if mando == "sim":
        chance += 10

    if mirassol_posicao < adversario_posicao:
        chance += 10

    chance -= derrotas_adversario * 10

    if chance > 100:
        chance = 100
    elif chance < 0:
        chance = 0

    return chance

def main():
    print("=== Agente Especializado: Chance de Vitória do Mirassol ===")

    vitorias_mirassol = obter_int_input("Quantas vitórias o Mirassol teve nos últimos 5 jogos? (0 a 5): ", 0, 5)
    resultado_primeiro_turno = obter_str_input("Qual foi o resultado do primeiro turno contra o mesmo adversário? (vitoria, empate, derrota): ", ["vitoria", "empate", "derrota"])
    mando = obter_str_input("O Mirassol joga em casa? (sim ou nao): ", ["sim", "nao"])
    mirassol_posicao = obter_int_input("Qual a posição do Mirassol na tabela? (1 a 20): ", 1, 20)
    adversario_posicao = obter_int_input("Qual a posição do adversário na tabela? (1 a 20): ", 1, 20)
    derrotas_adversario = obter_int_input("Quantas derrotas o adversário teve nos últimos 5 jogos? (0 a 5): ", 0, 5)

    chance = calcular_chance_vitoria(vitorias_mirassol, resultado_primeiro_turno, mando, mirassol_posicao, adversario_posicao, derrotas_adversario)

    print(f"\n>> Chance estimada de vitória do Mirassol: {chance}%")

if __name__ == "__main__":
    main()
