# Esta aplicação utiliza a programação linear para solucionar um clássico problema da mistura,
# auxiliando a avaliar a combinação ideal de serviços para maximizar o lucro da operação

from pulp import *

# Cria o modelo
modelo = LpProblem("LucroMax", LpMaximize)

# Variáveis de decisão
x1 = LpVariable("Essencial", lowBound=0, cat="Integer")
x2 = LpVariable("Intermediário", lowBound=0, cat="Integer")
x3 = LpVariable("Avançado", lowBound=0, cat="Integer")

# Descrição dos preços
essencial = 299
inter = 599
avancado = 1200

# Tempo de desenvolvimento
tempo_essencial = 3
tempo_inter = 4
tempo_avancado = 8

# Horas disponíveis
limite_horas = (16*8)

# Função objetivo. Preço por produto.
modelo += essencial*x1 + inter*x2 + avancado*x3

# Restrição de tempo. Tempo de desenvolvimento por produto.
modelo += tempo_essencial*x1 + tempo_inter*x2 + tempo_avancado*x3 <= limite_horas

# Resolve
modelo.solve()

# Resultado
print(f"x1 = {x1.value()} "
      f"\nx2 = {x2.value()} "
      f"\nx3 = {x3.value()} "
      f"\nFaturamento total = R${value(modelo.objective)}")