from util.validacao import validar_nome, validar_nota, validar_cep
from util.cep import buscar_endereco
from util.calculos import media, aprovado
from util.banco import inserir_registro
# from util.banco import inserir_registro # Deixei comentado por enquanto

def cadastrar_aluno_cli():
    """
    Conduz o cadastro de um aluno pelo terminal.
    Valida cada campo antes de prosseguir.
    """
    print("\n=== Cadastro de Aluno ===\n")
    
    # --- LAÇO DO NOME (Estava certinho!) ---
    while True:
        try:
            nome = validar_nome(input("Digite o nome do aluno: "))
            break # Só sai do loop se validar com sucesso
        except ValueError as e:
            print(f"Erro: {e}")

    # --- LAÇOS DAS NOTAS ---
    while True:
        try:
            n1 = validar_nota(input("Digite a Nota 1: "), campo="Nota 1")
            break # Movi para cá!
        except ValueError as e:
            print(f"Erro: {e}")
            
    while True:
        try:
            n2 = validar_nota(input("Digite a Nota 2: "), campo="Nota 2")
            break # Movi para cá!
        except ValueError as e:
            print(f"Erro: {e}")
    
    # --- LAÇO DO CEP E ENDEREÇO ---
    while True:
        try:
            cep = validar_cep(input("Digite o CEP do aluno: "))
            
            # Se o CEP for válido, buscamos o endereço na internet
            endereco = buscar_endereco(cep)
            
            if endereco:
                print(f"Endereço: {endereco['rua']} - {endereco['cidade']}/{endereco['estado']}")
                numero = input("Digite o número do Endereço: ").strip()
                break # Encontrou tudo? Então quebra o laço!
            else:
                print(" CEP não encontrado na base de dados. Tente novamente.")
                
        except ValueError as e:
            print(f"Erro: {e}")

    # --- Processar a Regra de Negócio ---
    m = media(n1, n2)
    status = aprovado(m)
    
    # Print temporário para você ver que funcionou!
    print(f"\nResumo: {nome} teve média {m}. Aprovado? {status}")

    # --- Persistir os Dados no Banco
    # inserir_registro(nome, n1, n2)

def listar_alunos_cli() -> None:
    """Exibe todos os alunos cadastrados no terminal."""
    pass # Use 'pass' para funções vazias por enquanto

def iniciar() -> None:
    # criar_tabela()
    cadastrar_aluno_cli()
    # listar_alunos_cli()