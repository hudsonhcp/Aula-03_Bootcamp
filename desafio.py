# 1) Solicita ao usuário que digite seu nome

nome_valido = False


while nome_valido is False:
    try:
        nome = input('Digite seu nome: ')

        if any(c.isdigit() for c in nome):
            print('Não pode haver número no seu nome.')
        elif nome.isspace():
            print('Você digitou somente espaço.')
        elif len(nome) == 0:
            print('Você não digitou nada.')
        else:
            print(f'Olá, {nome}! Seu nome foi computado.')
            nome_valido = True
    except ValueError as e:
        print(e)

# 2) Solicita ao usuário que digite o valor do seu salário
# Converte a entrada para um número de ponto flutuante

salario_valido = False

while salario_valido is False:
    try:
        salario = float(input('Digite o valor do seu salário: '))
    except ValueError:
        # não foi possível converter para float
        print('Você digitou um valor inválido para o salário.')
        continue

    # só aceitamos valores positivos
    if salario <= 0:
        print('Digite um salário positivo. Você não é voluntário.')
        continue

    # tudo certo, marcamos como válido
    print('Entrada do salário processada com sucesso.')
    salario_valido = True

# 3) Solicita ao usuário que digite o valor do bônus recebido
# Converte a entrada para um número de ponto flutuante


bonus_valido = False

while bonus_valido is False:

    try:
        bonus = float(input('Digite o valor do bônus recebido (%): ')) / 100

    except ValueError:
        print('Você digitou um valor inválido para o bônus.')

    else:
        print('Entrada do bônus processada com sucesso.')
        bonus_valido = True

# 4) Calcule o valor do bônus final

CONSTANTE = 1000

kpi_bonus = CONSTANTE + salario * bonus

# 5) Imprima cálculo do KPI para o usuário

print(f'{nome}, seu KPI Bônus é de R$ {kpi_bonus:.2f}.')

# 6) Imprime a mensagem personalizada incluindo o nome do usuário, salário e bônus

# Bônus: Quantos bugs e riscos você consegue identificar nesse programa?

# Integre na solução anterior um fluxo de While que repita o fluxo até que o usuário insira as informações corretas