from util import media, aprovado, mensagem
from util import criar_tabela, inserir_registro, listar_registros

criar_tabela()

nome = input("Nome: ")
# shift + alt + seta para baixo = copia a linha
n1 = float(input("Nota 1: "))
# ctrl + d = troca o texto que está selecionado
n2 = float(input("Nota 2: "))

media = media(n1,n2)
status = aprovado(media)

# salvar aluno no banco
inserir_registro(nome,n1,n2)

# listar o(s) registro(s)
for aluno in listar_registros():
    print(aluno)




