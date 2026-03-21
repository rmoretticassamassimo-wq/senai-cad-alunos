from util import media, aprovado, mensagem


nome = input("Nome: ")
# shift + alt + seta para baixo = copia a linha
n1 = float(input("Nota 1: "))
# ctrl + d = troca o texto que está selecionado
n2 = float(input("Nota 2: "))

media = media(n1,n2)
status = aprovado(media)
print(mensagem(nome,media,status))



