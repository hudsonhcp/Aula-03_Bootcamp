#%%
### Exercício 1: Verificação de Qualidade de Dados
# Você está analisando um conjunto de dados de vendas e precisa garantir que todos os registros tenham valores positivos para `quantidade` e `preço`. Escreva um programa que verifique esses campos e imprima "Dados válidos" se ambos forem positivos ou "Dados inválidos" caso contrário.

condicao = False

while condicao == False:

    try:
        quantidade = int(input("Digite a quantidade: "))
        preço = float(input('Digite o valor do produto: R$ '))

    except:
        print('Dados cadastrados incorretamente. Cadastre os dados corretamente')

    else:
        if (preço and quantidade) > 0:
            print('Dados válidos!!!')
            condicao = True

print(f"Quantidade: {quantidade}\nPreço: {preço}")

#%%
### Exercício 2: Classificação de Dados de Sensor
# Imagine que você está trabalhando com dados de sensores IoT. Os dados incluem medições de temperatura. Você precisa classificar cada leitura como 'Baixa', 'Normal' ou 'Alta'. Considerando que:



#%%
### Exercício 3: Filtragem de Logs por Severidade
# Você está analisando logs de uma aplicação e precisa filtrar mensagens com severidade 'ERROR'.
# Cada log é um dicionário com chaves 'timestamp', 'level' e 'message'.
# Se houver vários registros, coloque-os em uma lista e itere sobre ela.

logs = [
    {'timestamp': '2021-06-23 10:00:00', 'level': 'INFO',    'message': 'Iniciando sistema'},
    {'timestamp': '2021-06-23 10:05:00', 'level': 'ERROR',   'message': 'Falha na conexão'},
    {'timestamp': '2021-06-23 10:10:00', 'level': 'WARNING', 'message': 'Uso de memória alto'},
]

for l in logs:
    if l.get('level') == 'ERROR':
        print(f"{l['timestamp']} - {l['message']}")


#%%
### Exercício 4: Validação de Dados de Entrada
# Antes de processar os dados de usuários em um sistema de recomendação, você precisa garantir que cada usuário tenha idade entre 18 e 65 anos e tenha fornecido um email válido. Escreva um programa que valide essas condições e imprima "Dados de usuário válidos" ou o erro específico encontrado.
from datetime import datetime

ano = datetime.now().year

condicao = True

while condicao:
    try:
        nascimento = int(input('Em qual ano você nasceu'))
        email = input("Digite seu e-mail: ")
    except: # type: ignore
        print("Digite os dados corretamente")
    else:
        idade = ano - nascimento
        if ((idade) >= 18 and  (idade) <= 65) and "@" in email:
            print("Dados usuários válidos.")
            condicao = False

print(f"Idade: {idade}\nE-mail: {email}")


#%%
### Exercício 5: Detecção de Anomalias em Dados de Transações
# Você está trabalhando em um sistema de detecção de fraude e precisa identificar transações suspeitas. Uma transação é considerada suspeita se o valor for superior a R$ 10.000 ou se ocorrer fora do horário comercial (antes das 9h ou depois das 18h). Dada uma transação como `transacao = {'valor': 12000, 'hora': 20}`, verifique se ela é suspeita.

transacoes = [{'valor': 12000, 'hora': 20},
              {'valor': 1000, 'hora': 16},
              {'valor': 12000, 'hora': 12},
              {'valor': 5000, 'hora': 20},
              {'valor': 5000, 'hora': 14}]

for _ in transacoes:
    condicao_hora = (_["hora"] >= 0 and _["hora"] < 9) or (_["hora"] > 18 and _["hora"] <= 24)
    condicao_dinheiro = _["valor"] > 10000
    if condicao_hora or condicao_dinheiro:
        print(f"{_}\nCondição Suspeita")


#%%
### Exercício 6. Contagem de Palavras em Textos
# Objetivo:** Dado um texto, contar quantas vezes cada palavra única aparece nele.

texto = "A salada de frutas esta muito gostosa , mas esta salada de frutas não é chocolate e sim uma salada de frutas ."

palavras = texto.split(' ')

dict_palavras = {}

for p in palavras:
    if p in dict_palavras:
        if p in ['.', ',', ':', ';']:
            pass
        else:
            dict_palavras[p] += 1
    else:
        if p in ['.', ',', ':', ';']:
            pass
        else:
            dict_palavras[p] = 1

dict_palavras

#%%
### Exercício 7. Normalização de Dados
# Objetivo:** Normalizar uma lista de números para que fiquem na escala de 0 a 1.

#%%
### Exercício 8. Filtragem de Dados Faltantes
# Objetivo:** Dada uma lista de dicionários representando dados de usuários, filtrar aqueles que têm um campo específico faltando

#%%
### Exercício 9. Extração de Subconjuntos de Dados
# Objetivo:** Dada uma lista de números, extrair apenas aqueles que são pares.

import random

random.randint(1,100)

lista_de_numeros = [random.randint(1,100) for i in range(100)]
pares = [i for i in lista_de_numeros if i%2 == 0]

print("Os números pares são: ", end = "")
for p in pares:
    if p == pares[-1]:
        print(f"{p}", end = ".")
    else:
        print(f"{p}", end = ", ")

#%%
### Exercício 10. Agregação de Dados por Categoria
# Objetivo:** Dado um conjunto de registros de vendas, calcular o total de vendas por categoria.

#%%
### Exercícios com WHILE

### Exercício 11. Leitura de Dados até Flag
# Ler dados de entrada até que uma palavra-chave específica ("sair") seja fornecida.

condicao = True

while condicao:
    palavra = input("Digite um número ou sair para encerrar o programa: ").lower()
    if palavra == "sair":
        print('Programa encerado.')
        condicao = False
    else:
        print("Continuando...")

#%%
### Exercício 12. Validação de Entrada
# Solicitar ao usuário um número dentro de um intervalo específico até que a entrada seja válida.

condicao = True

while condicao:
    try:
        numero = int(input("Digite um número inteiro entre 40 e 60"))
        if numero < 40 or numero > 60:
            print('Número inválido!')
        else:
            print('Correto. Encerrando o programa.')
            condicao = False
    except:
        print("Digite um número inteiro!!!")

#%%
### Exercício 13. Consumo de API Simulado
# Simular o consumo de uma API paginada, onde cada "página" de dados é processada em loop até que não haja mais páginas.

#%%
### Exercício 14. Tentativas de Conexão
# Simular tentativas de reconexão a um serviço com um limite máximo de tentativas.

#%%
### Exercício 15. Processamento de Dados com Condição de Parada
# Processar itens de uma lista até encontrar um valor específico que indica a parada.

lista = [random.randint(1,100) for i in range(100)]
maior = max(lista)

for l in lista:
    if l == maior:
        print(f"Esse é o maior número da lista: {maior}!!!")
        break
    else:
        print(l)