# Imports do próprio módulo
from typing import IO, Any

import numpy as np
import pandas as pd  # type: ignore[import-untyped]

# Imports de módulos externos
from cfinterface.components.block import Block
from cfinterface.components.field import Field
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idecomp.config import MAX_ESTAGIOS, MAX_UTES


def _colunas_separador(separador: str) -> list[tuple[int, int]]:
    # As colunas de uma tabela do relgnl são delimitadas pelos X da linha
    # separadora (X---X---X). Cada coluna começa no X à sua esquerda, que é
    # branco nas linhas de dados, exceto quando um valor ocupa uma coluna a
    # mais, como as durações de 100 h ou mais nas linhas MENSAL e Mes.
    marcas = [i for i, c in enumerate(separador) if c == "X"]
    return [(fim - inicio, inicio) for inicio, fim in zip(marcas, marcas[1:])]


def _linha_operacao(separador: str, cabecalho: str) -> Line:
    # Após as colunas de geração e duração de cada patamar vêm o custo e, em
    # algumas tabelas, a data de início da semana.
    colunas = _colunas_separador(separador)
    num_patamares = cabecalho.count("pat_")
    finais = len(colunas) - 4 - 2 * num_patamares
    if num_patamares < 1 or finais not in (1, 2):
        raise ValueError(
            f"Tabela do relgnl com {len(colunas)} colunas na linha separadora"
            f" e {num_patamares} patamares no cabeçalho: {separador.rstrip()!r}"
        )
    if finais == 1:
        # Sem a coluna da data, ela é lida após o fim da linha, em branco.
        tamanho, inicio = colunas[-1]
        colunas.append((tamanho, inicio + tamanho))
    return Line(
        [
            LiteralField(*colunas[0]),
            LiteralField(*colunas[1]),
            IntegerField(*colunas[2]),
            LiteralField(*colunas[3]),
        ]
        + [FloatField(*c, 2) for c in colunas[4:-1]]
        + [LiteralField(*colunas[-1])]
    )


class BlocoDadosUsinasRelgnl(Block):
    """
    Bloco com as informações de eco dos dados gerais
    utilizados na execução do caso.
    """

    __slots__: list[str] = []

    BEGIN_PATTERN = "Relatorio  dos  Dados  de  Usinas  Termicas GNL"
    END_PATTERN = ""

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoDadosUsinasRelgnl):
            return False
        bloco: BlocoDadosUsinasRelgnl = o
        if not all(
            [
                isinstance(self.data, pd.DataFrame),
                isinstance(o.data, pd.DataFrame),
            ]
        ):
            return False
        else:
            return self.data.equals(bloco.data)

    # Override
    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        def converte_tabela_em_df() -> pd.DataFrame:
            df = pd.DataFrame(tabela, columns=cols)
            df["codigo_usina"] = numeros
            df["nome_usina"] = usinas
            df["nome_submercado"] = subsistemas
            df["estagio"] = estagios
            df = df[
                ["codigo_usina", "nome_usina", "nome_submercado", "estagio"]
                + cols
            ]
            return df

        file.readline()
        separador = file.readline()
        colunas = _colunas_separador(separador)
        num_patamares, resto = divmod(len(colunas) - 4, 3)
        if resto != 0 or num_patamares < 1:
            raise ValueError(
                f"Tabela do relgnl com {len(colunas)} colunas na linha"
                " separadora, que não são 4 colunas fixas e 3 por patamar:"
                f" {separador.rstrip()!r}"
            )
        linha_usina = Line(
            [
                IntegerField(*colunas[0]),
                LiteralField(*colunas[1]),
                LiteralField(*colunas[2]),
                IntegerField(*colunas[3]),
            ]
            + [FloatField(*c, 2) for c in colunas[4:]]
        )
        cols = [
            f"{nome}_patamar_{p}"
            for p in range(1, num_patamares + 1)
            for nome in ("geracao_minima", "geracao_maxima", "custo")
        ]
        # Salta o cabeçalho e a linha separadora que o fecha
        for _ in range(3):
            file.readline()

        numeros: list[int] = []
        usinas: list[str] = []
        subsistemas: list[str] = []
        estagios: list[int] = []

        tabela = np.zeros((MAX_ESTAGIOS * MAX_UTES, len(cols)))

        i = 0
        num_atual = 0
        usina_atual = ""
        subsis_atual = ""
        while True:
            # Confere se a leitura não acabou
            linha = file.readline()
            if "X---X----------X" in linha:
                tabela = tabela[:i, :]
                self.data = converte_tabela_em_df()
                break
            # Senão, lê mais uma linha
            dados = linha_usina.read(linha)
            # Verifica se começa uma nova UTE na linha
            if len(linha[4:7].strip()) > 0:
                num_atual = dados[0]
                usina_atual = dados[1]
                subsis_atual = dados[2]
            # Lê as propriedades existentes em todas as linhas
            numeros.append(num_atual)
            usinas.append(usina_atual)
            subsistemas.append(subsis_atual)
            estagios.append(dados[3])
            tabela[i, :] = dados[4:]
            i += 1


class BlocoComandosUsinasAjustesTGRelgnl(Block):
    """
    Bloco com as informações de eco dos dados gerais
    utilizados na execução do caso.
    """

    __slots__ = ["__linha"]

    BEGIN_PATTERN = "usinas GNL com possiveis ajustes devido a registros TG"
    END_PATTERN = ""

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoComandosUsinasAjustesTGRelgnl):
            return False
        bloco: BlocoComandosUsinasAjustesTGRelgnl = o
        if not all(
            [
                isinstance(self.data, pd.DataFrame),
                isinstance(o.data, pd.DataFrame),
            ]
        ):
            return False
        else:
            return self.data.equals(bloco.data)

    # Override
    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        def converte_tabela_em_df() -> pd.DataFrame:
            colunas = [f"patamar_{p}" for p in range(1, num_patamares + 1)]
            df = pd.DataFrame(tabela, columns=colunas)
            df["codigo_usina"] = numeros
            df["nome_usina"] = usinas
            df["lag"] = lags
            df["nome_submercado"] = subsistemas
            df["semana"] = semanas
            df = df[
                [
                    "codigo_usina",
                    "nome_usina",
                    "lag",
                    "nome_submercado",
                    "semana",
                ]
                + colunas
            ]
            return df

        file.readline()
        file.readline()
        num_patamares = len(
            [e for e in file.readline().strip().split(" ") if len(e) > 2]
        )
        file.readline()
        file.readline()
        campo_usi: list[Field] = [
            IntegerField(3, 3),
            LiteralField(11, 8),
            IntegerField(3, 20),
            LiteralField(6, 24),
            LiteralField(11, 31),
        ]
        campos_cmos: list[Field] = [
            FloatField(11, 43 + i * 11, 2) for i in range(num_patamares)
        ]
        self.__linha = Line(campo_usi + campos_cmos)
        numeros: list[int] = []
        usinas: list[str] = []
        lags: list[int] = []
        subsistemas: list[str] = []
        semanas: list[str] = []
        tabela = np.zeros((MAX_UTES * MAX_ESTAGIOS, num_patamares))
        i = 0
        while True:
            linha: str = file.readline()
            if len(linha) < 3:
                tabela = tabela[:i, :]
                self.data = converte_tabela_em_df()
                break
            dados = self.__linha.read(linha)
            numeros.append(dados[0])
            usinas.append(dados[1])
            lags.append(dados[2])
            subsistemas.append(dados[3])
            semanas.append(dados[4])
            tabela[i, :] = dados[5:]
            i += 1


class BlocoComandosUsinasAjustesRERelgnl(Block):
    """
    Bloco com as informações de eco dos dados gerais
    utilizados na execução do caso.
    """

    __slots__ = ["__linha"]

    BEGIN_PATTERN = "ajustes devido a Restricoes Eletricas Especiais"
    END_PATTERN = ""

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoComandosUsinasAjustesRERelgnl):
            return False
        bloco: BlocoComandosUsinasAjustesRERelgnl = o
        if not all(
            [
                isinstance(self.data, pd.DataFrame),
                isinstance(o.data, pd.DataFrame),
            ]
        ):
            return False
        else:
            return self.data.equals(bloco.data)

    # Override
    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        def converte_tabela_em_df() -> pd.DataFrame:
            colunas = [f"patamar_{p}" for p in range(1, num_patamares + 1)]
            df = pd.DataFrame(tabela, columns=colunas)
            df["codigo_usina"] = numeros
            df["nome_usina"] = usinas
            df["lag"] = lags
            df["nome_submercado"] = subsistemas
            df["estagio"] = semanas
            df = df[
                [
                    "codigo_usina",
                    "nome_usina",
                    "lag",
                    "nome_submercado",
                    "estagio",
                ]
                + colunas
            ]
            return df

        # Salta duas linhas
        file.readline()
        file.readline()
        num_patamares = len(
            [e for e in file.readline().strip().split(" ") if len(e) > 2]
        )
        file.readline()
        file.readline()
        campo_usi: list[Field] = [
            IntegerField(3, 3),
            LiteralField(11, 8),
            IntegerField(3, 20),
            LiteralField(6, 24),
            IntegerField(9, 31),
        ]
        campos_cmos: list[Field] = [
            FloatField(11, 41 + i * 11, 2) for i in range(num_patamares)
        ]
        self.__linha = Line(campo_usi + campos_cmos)
        numeros: list[int] = []
        usinas: list[str] = []
        lags: list[int] = []
        subsistemas: list[str] = []
        semanas: list[str] = []
        tabela = np.zeros((MAX_UTES * MAX_ESTAGIOS, num_patamares))
        i = 0
        while True:
            linha: str = file.readline()
            if len(linha) < 3:
                tabela = tabela[:i, :]
                self.data = converte_tabela_em_df()
                break
            dados = self.__linha.read(linha)
            numeros.append(dados[0])
            usinas.append(dados[1])
            lags.append(dados[2])
            subsistemas.append(dados[3])
            semanas.append(dados[4])
            tabela[i, :] = dados[5:]
            i += 1


class BlocoRelatorioOperacaoRelgnl(Block):
    """
    Bloco com as informações de eco dos dados gerais
    utilizados na execução do caso.
    """

    __slots__ = ["__linha_cenario"]

    BEGIN_PATTERN = "RELATORIO  DA  OPERACAO  TERMICA E CONTRATOS"
    END_PATTERN = "RELATORIO  DA  OPERACAO  TERMICA E CONTRATOS"

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha_cenario = Line(
            [IntegerField(2, 34), IntegerField(4, 47), FloatField(8, 67, 6)]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoRelatorioOperacaoRelgnl):
            return False
        bloco: BlocoRelatorioOperacaoRelgnl = o
        if not all(
            [
                isinstance(self.data, pd.DataFrame),
                isinstance(o.data, pd.DataFrame),
            ]
        ):
            return False
        else:
            return self.data.equals(bloco.data)

    # Override
    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        def converte_tabela_para_df() -> pd.DataFrame:
            # Sem tabelas no relatório, as colunas são as de 3 patamares.
            num_patamares = max((len(p) // 2 for p in patamares), default=3)
            cols = [
                f"{nome}_patamar_{p}"
                for p in range(1, num_patamares + 1)
                for nome in ("geracao", "duracao")
            ]
            df = pd.DataFrame(
                [p + [None] * (2 * num_patamares - len(p)) for p in patamares],
                columns=cols,
                dtype=np.float64,
            )
            df["custo"] = np.array(custos, dtype=np.float64)
            cols.append("custo")
            df["estagio"] = periodo
            df["cenario"] = cenario
            df["probabilidade"] = probabilidade
            df["nome_submercado"] = subsistemas
            df["nome_usina"] = usinas
            df["lag"] = lags
            df["semana"] = estagios
            df["data_inicio_semana"] = inicio_semanas
            df = df[
                [
                    "estagio",
                    "cenario",
                    "probabilidade",
                    "nome_submercado",
                    "nome_usina",
                    "lag",
                    "semana",
                    "data_inicio_semana",
                ]
                + cols
            ]
            return df

        # Variáveis auxiliares
        str_tabela = "Sinalizacao de Despacho antecipado em k meses"

        subsistemas: list[str] = []
        usinas: list[str] = []
        lags: list[int] = []
        estagios: list[str] = []
        inicio_semanas: list[str] = []
        patamares: list[list[float | None]] = []
        custos: list[float | None] = []

        # Salta duas linhas e extrai o estágio / cenário
        file.readline()
        file.readline()
        dados = self.__linha_cenario.read(file.readline())
        periodo: int = dados[0]
        cenario: int = dados[1]
        probabilidade: float = dados[2]

        # A linha das tabelas de cada usina, que vem da sua linha separadora
        linha_operacao: Line | None = None
        while True:
            ultima_linha = file.tell()
            linha = file.readline()
            # Verifica se acabou
            if self.ends(linha) or len(linha) == 0:
                file.seek(ultima_linha)
                self.data = converte_tabela_para_df()
                break
            # Senão, procura a linha que identifica o subsistema
            if str_tabela in linha:
                separador = file.readline()
                linha_operacao = _linha_operacao(separador, file.readline())
                # Salta a linha das unidades e a separadora que fecha o
                # cabeçalho
                for _ in range(2):
                    file.readline()
            elif len(linha) < 5:
                linha_operacao = None
            # Se está lendo um subsistema e achou a linha de valores médios
            elif linha_operacao is not None:
                dados = linha_operacao.read(linha)
                subsistemas.append(dados[0])
                usinas.append(dados[1])
                lags.append(dados[2])
                estagios.append(dados[3])
                patamares.append(dados[4:-2])
                custos.append(dados[-2])
                inicio_semanas.append(dados[-1])
