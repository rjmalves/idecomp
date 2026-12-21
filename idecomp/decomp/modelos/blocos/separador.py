def colunas_separador(separador: str) -> list[tuple[int, int]]:
    """
    Obtém as colunas de uma tabela de relatório do DECOMP a partir da sua
    linha separadora (X---X---X).

    Cada coluna começa no X à sua esquerda, que é branco nas linhas de dados,
    exceto quando um valor ocupa uma coluna a mais, como as durações de
    100 h ou mais do relgnl.

    :return: O tamanho e a posição inicial de cada coluna, para os campos
        do cfinterface.
    :rtype: list[tuple[int, int]]
    """
    marcas = [i for i, c in enumerate(separador) if c == "X"]
    return [(fim - inicio, inicio) for inicio, fim in zip(marcas, marcas[1:])]
