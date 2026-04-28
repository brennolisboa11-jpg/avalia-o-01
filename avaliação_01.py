# sistema de notas de alunos

notas = []

print('🏧  --- Bem-vindo ao sistema de notas ---')

turma = []

qtd = int(input("Quantos alunos? "))

i = 0
while i < qtd:
    print("\nAluno", i+1)
    
    nome = input("Nome: ")
    
    nota_1 = float(input("Nota 1: "))
    nota_2 = float(input("Nota 2: "))
    nota_3 = float(input("Nota 3: "))
    
    media = (nota_1 + nota_2 + nota_3) / 3
    
    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperacao"
    else:
        situacao = "Reprovado"
    
    # guardando tudo
    aluno = [nome, nota_1, nota_2, nota_3, media, situacao]
    turma.append(aluno)
    
    i = i + 1

print("\n--- RESULTADO ---")

for aluno in turma:
    print("\nNome:", aluno[0])
    print("Notas:", aluno[1], aluno[2], aluno[3])
    print("Media:", aluno[4])
    print("Situacao:", aluno[5])