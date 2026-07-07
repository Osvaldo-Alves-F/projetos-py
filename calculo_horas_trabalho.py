print("=" * 40)
print("CALCULADORA DE SALÁRIO POR HORA")
print("=" * 40)

salario = float(input("Salário mensal (R$): "))
dias = int(input("Dias trabalhados no mês: "))
horas = float(input("Horas trabalhadas por dia: "))

salario_diario = salario / dias
salario_hora = salario_diario / horas
horas_mes = dias * horas

print("\n" + "=" * 40)
print("RESUMO")
print("=" * 40)
print(f"Salário mensal........: R$ {salario:,.2f}")
print(f"Dias trabalhados......: {dias}")
print(f"Horas por dia.........: {horas}")
print(f"Horas no mês..........: {horas_mes}")
print(f"Salário por dia.......: R$ {salario_diario:,.2f}")
print(f"Salário por hora......: R$ {salario_hora:,.2f}")
print("=" * 40)