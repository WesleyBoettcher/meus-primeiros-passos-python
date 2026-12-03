pessoas = []
maioridade = menoridade = mais = 0
velho = ''
for c in range(0,5):
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    pessoas.append([nome,idade])
print('-' * 30)
for p in pessoas:
    print(f'Nome: {p[0]:^8}  -  Idade: {p[1]} anos')
    if p[1] >= 18:
        maioridade += 1
    else:
        menoridade += 1
    if p[1] > mais:
        mais = p[1]
        velho = p[0]
print('...')
print(f'Maiores de idade: {maioridade}')
print(f'Menores de idade: {menoridade}')
print(f'A pessoa mais velha é {velho}, tem {mais} anos')








