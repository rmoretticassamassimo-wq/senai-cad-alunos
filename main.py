from util import media, aprovado, mensagem
from util import criar_tabela, inserir_registro, listar_registros
from util import buscar_endereco

criar_tabela()

nome = input("Nome: ")
# shift + alt + seta para baixo = copia a linha
n1 = float(input("Nota 1: "))
# ctrl + d = troca o texto que está selecionado
n2 = float(input("Nota 2: "))
cep = input("CEP do aluno: ")
num_endereco = input("Digite o número do endereço: ")

endereco = buscar_endereco(cep)
print(endereco)


media = media(n1,n2)
status = aprovado(media)

# salvar aluno no banco
# inserir_registro(nome,n1,n2)

# listar o(s) registro(s)
# for aluno in listar_registros():
#     print(aluno)




