# util/validacao.py
"""
Responsabilidade única: validar dados de entrada
do usuário
Nenhuma lógica de janela, banco ou cálculo entra aqui.
"""

def validar_nome(nome: str) -> str:
    """
    Valida se o nome não está vazio:
    Retorna o nome sem espaço extras
    Levanta uma Exceção se a validação estiver inválida
    """
    nome = nome.strip() # elimina espaços extras
    if not nome:
        raise ValueError("O nome não pode estar vazio.")
    
    return nome


def validar_nota(valor_str: str, campo: str = "Nota") -> float:
    """
    Valida se uma string representa uma nota entre 0 e 10.
    Retorna o float(número decimal)
    Levanta uma Exceção se não estiver no intervalo
    """
    try:
        nota = float(valor_str)
    except ValueError:
        raise ValueError(f"{campo}: '{valor_str}' não é um número válido. Ex: 7.5")

    # O 'if' agora está alinhado corretamente, fora do 'except'
    if not 0 <= nota <= 10:
        raise ValueError(f"{campo}: o valor '{valor_str}' está fora do intervalo (0 a 10).")

    # O 'return' que estava faltando para devolver a nota para o cálculo!
    return nota


def validar_cep(cep: str) -> str:
    """
    Valida o formato básico do CEP (somente 8 dígitos, 8 caracteres).
    Retorna o CEP sem traço.
    Levanta uma Exceção se o formato for inválido.
    """
    cep = cep.strip().replace("-","")
    if not cep.isdigit() or len(cep) != 8:
        raise ValueError(f"CEP {cep} inválido. Use o formato: 12345-678")
    
    return cep