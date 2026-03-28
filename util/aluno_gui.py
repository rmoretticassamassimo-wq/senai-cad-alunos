import tkinter as tk
from tkinter import messagebox # Isso serve para abrir aquelas janelinhas de aviso (pop-up)

from util.validacao import validar_nome, validar_nota, validar_cep
from util.cep import buscar_endereco
from util.calculos import media, aprovado
# from util.banco import inserir_registro

def iniciar() -> None:
    # Cria a janela principal
    janela = tk.Tk()
    janela.title("Cadastro de Alunos")
    janela.resizable(False, False)
    janela.configure(padx=16,pady=16)

    # --- CAMPOS DA TELA ---
    tk.Label(janela, text="NOME").grid(row=0, column=0, sticky="w", pady=4)
    entry_nome = tk.Entry(janela, width=32)
    entry_nome.grid(row=0, column=1, pady=4)

    tk.Label(janela, text="Nota 1").grid(row=1, column=0, sticky="w", pady=4)
    entry_n1 = tk.Entry(janela, width=32)
    entry_n1.grid(row=1, column=1, pady=4)

    tk.Label(janela, text="Nota 2").grid(row=2, column=0, sticky="w", pady=4)
    entry_n2 = tk.Entry(janela, width=32)
    entry_n2.grid(row=2, column=1, pady=4)

    tk.Label(janela, text="CEP").grid(row=3, column=0, sticky="w", pady=4)
    entry_cep = tk.Entry(janela, width=32)
    entry_cep.grid(row=3, column=1, pady=4)

    # Label de feedback do endereço encontrado
    label_endereco = tk.Label(janela, text="Endereço aparecerá aqui...", fg="gray", wraplength=280)
    label_endereco.grid(row=4, column=0, columnspan=2, pady=4)

    # --- A INTELIGÊNCIA DO BOTÃO ---
    def processar_cadastro():
        # O try/except vai "pegar" os erros do segurança (validacao.py)
        try:
            # O .get() puxa o texto que o usuário digitou na caixinha
            nome = validar_nome(entry_nome.get())
            n1 = validar_nota(entry_n1.get(), "Nota 1")
            n2 = validar_nota(entry_n2.get(), "Nota 2")
            cep = validar_cep(entry_cep.get())

            # Se passou nas validações, busca o CEP
            endereco = buscar_endereco(cep)
            if endereco:
                # Atualiza aquele texto cinza com o endereço real
                label_endereco.config(text=f"{endereco['rua']}, {endereco['cidade']} - {endereco['estado']}")
            else:
                label_endereco.config(text="CEP não encontrado na internet.")

            # Calcula a média
            m = media(n1, n2)
            status = aprovado(m)
            texto_status = "APROVADO" if status else "REPROVADO"

            # Mostra uma janelinha de sucesso!
            mensagem_final = f"Aluno: {nome}\nMédia: {m:.2f}\nStatus: {texto_status}"
            messagebox.showinfo("Sucesso!", mensagem_final)

        except ValueError as erro:
            # Se o segurança barrar algo, mostra uma janelinha de erro vermelha
            messagebox.showerror("Erro de Validação", str(erro))


    # --- O BOTÃO EM SI ---
    # O comando 'command=processar_cadastro' é o que liga o botão à função que criamos acima
    btn_cadastrar = tk.Button(janela, text="Calcular e Cadastrar", command=processar_cadastro, bg="lightblue")
    btn_cadastrar.grid(row=5, column=0, columnspan=2, pady=10, ipadx=20)

    # --- A MÁGICA: ISSO SEGURA A JANELA ABERTA ---
    janela.mainloop()