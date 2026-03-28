import tkinter as tk
from tkinter import messagebox

from util.validacao import validar_nome, validar_nota, validar_cep
from util.cep import buscar_endereco
from util.calculos import media, aprovado
from util.banco import inserir_registro # <-- AGORA O ARQUIVISTA TÁ TRABALHANDO!

def iniciar() -> None:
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
    
    # NOVO CAMPO: Adicionamos o Número que faltava para o banco de dados!
    tk.Label(janela, text="Número (Casa)").grid(row=4, column=0, sticky="w", pady=4)
    entry_numero = tk.Entry(janela, width=32)
    entry_numero.grid(row=4, column=1, pady=4)

    label_endereco = tk.Label(janela, text="Endereço aparecerá aqui...", fg="gray", wraplength=280)
    label_endereco.grid(row=5, column=0, columnspan=2, pady=4)

    # --- A INTELIGÊNCIA DO BOTÃO ---
    def processar_cadastro():
        try:
            nome = validar_nome(entry_nome.get())
            n1 = validar_nota(entry_n1.get(), "Nota 1")
            n2 = validar_nota(entry_n2.get(), "Nota 2")
            cep = validar_cep(entry_cep.get())
            numero = entry_numero.get().strip() # Pega o número digitado
            
            if not numero:
                raise ValueError("O Número do endereço não pode ficar vazio.")

            endereco = buscar_endereco(cep)
            if endereco:
                label_endereco.config(text=f"{endereco['rua']}, {endereco['cidade']} - {endereco['estado']}")
                
                # --- A HORA DA VERDADE: SALVAR NO BANCO ---
                # Enviamos as 9 informações para o banco.py guardar
                inserir_registro(
                    nome, n1, n2, 
                    endereco['rua'], endereco['bairro'], 
                    endereco['cidade'], endereco['estado'], 
                    numero, endereco['cep']
                )
                
                m = media(n1, n2)
                status = "APROVADO" if aprovado(m) else "REPROVADO"
                messagebox.showinfo("Sucesso!", f"Aluno {nome} cadastrado e salvo no banco de dados com sucesso!\nMédia: {m:.2f} ({status})")
                
                # Limpa os campos para o próximo cadastro
                entry_nome.delete(0, tk.END)
                entry_n1.delete(0, tk.END)
                entry_n2.delete(0, tk.END)
                entry_cep.delete(0, tk.END)
                entry_numero.delete(0, tk.END)
                label_endereco.config(text="Endereço aparecerá aqui...")

            else:
                messagebox.showerror("Erro de CEP", "CEP não encontrado na internet.")

        except ValueError as erro:
            messagebox.showerror("Erro de Validação", str(erro))

    btn_cadastrar = tk.Button(janela, text="Calcular e Salvar", command=processar_cadastro, bg="lightgreen")
    btn_cadastrar.grid(row=6, column=0, columnspan=2, pady=10, ipadx=20)

    janela.mainloop()