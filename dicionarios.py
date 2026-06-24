# CRIANDO UM DICIONARIO

#forma literal
pessoa_01 = {
    'nome' : 'Juca',
    'idade' : 33
}

print(pessoa_01)

#utilizando a função dict
pessoa_02 = dict([('nome', 'Ana'), ('idade', 27)])

print(pessoa_02)

#Um dicionario também pode armazenar outros tipos de coleções
pessoa_03 = {
    'nome' : 'João',
    'idade' : 17,
    'atividades' : ['Natação', 'Karate', 'Video-game']
}

print(pessoa_03)

#Acessando e manipulando dados
print(pessoa_01['nome'])
print(pessoa_02['nome'])
print(pessoa_03['nome'])

#Acessando a atividade karate da lista
print(pessoa_03['atividades'][1])

#Alterando um valor do dicionario
pessoa_01['nome'] = 'Juca Pereira'
print(pessoa_01['nome'])

#adicionando uma nova chave ao dicionario, cidade = RJ
pessoa_01['cidade'] = 'RJ'
print(pessoa_01)


#apagando um valor de chave
del pessoa_01['idade']
print(pessoa_01)

#Principais funçoes para dicionários
turma_01 = {
    'numero' : '1001',
    'serie' : '5b',
    'turno' : 'manhã',
    'sala' : 701,
    'alunos' : 35
}

#Exibe as chaves do dicionario
print(turma_01.keys())
#Exibe as valores armazenados no dicionario
print(turma_01.values())
#Exibe os pares de dados (chave e valor) no dicionario
print(turma_01.items())