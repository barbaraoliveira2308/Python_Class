#sua tarefa é completar o código para avaliar a seguinte expressão:

#Expressão matemática
#O resultado deve ser atribuído a y. Tenha cuidado - observe os operadores e mantenha suas prioridades em mente. Não hesite em usar quantos parênteses forem necessários.

#Você pode usar variáveis adicionais para encurtar a expressão (mas não é necessário). Teste seu código com cuidado.


#Dados de teste
#Exemplo de entrada:

#1
#Saída prevista:

#Output
#y = 0.6000000000000001
#Exemplo de entrada:

#10
#Saída prevista:

#Output
#y = 0.09901951266867294
#Exemplo de entrada:

#100
#Saída prevista:

#Output
#y = 0.009999000199950014
#Exemplo de entrada:

#-5
#Saída prevista:

#Output
#y = -0.19258202567760344


x = float(input("Digite o valor para x: "))
y= 1./(x +1./(x+1./(x +1)))


print("y =", y)





# usando a mesma estrutura ultilizei expressao (y*x) * (y+x)
x = float(input("Digite o valor para x para ver a expressao: "))
y= 5./(x +5./(x+5./(x +5)))

print("y =", (y * x) * (y+ x))
