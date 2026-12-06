# Rotinas de testes associadas ao arquivo relgnl.rvx do DECOMP
import pytest

from idecomp.decomp.modelos.relgnl import (
    BlocoDadosUsinasRelgnl,
    BlocoComandosUsinasAjustesTGRelgnl,
    BlocoComandosUsinasAjustesRERelgnl,
    BlocoRelatorioOperacaoRelgnl,
)

from idecomp.decomp.relgnl import Relgnl

from tests.mocks.mock_open import mock_open
from unittest.mock import MagicMock, patch

from tests.mocks.arquivos.relgnl import (
    MockDadosTermicasGNL,
    MockPossiveisAjustesRelGNL,
    MockPossiveisAjustesRERelGNL,
    MockRelatorioOperacao,
    MockRelGNL,
    MockDadosTermicasGNL5Patamares,
    MockPossiveisAjustesRelGNL5Patamares,
    MockPossiveisAjustesRERelGNL5Patamares,
    MockRelatorioOperacao5Patamares,
    MockRelatorioOperacaoPatamaresDiferentes,
)


def test_bloco_dados_termicas_relgnl():
    m: MagicMock = mock_open(read_data="".join(MockDadosTermicasGNL))
    b = BlocoDadosUsinasRelgnl()
    with patch("builtins.open", m):
        with open("", "") as fp:
            b.read(fp)

    assert b.data.shape[0] == 24
    assert b.data.shape[1] == 13
    assert b.data.iloc[0, 0] == 86
    assert b.data.iloc[0, 1] == "SANTA CRUZ"
    assert b.data.iloc[0, 2] == "SE"
    assert b.data.iloc[0, 3] == 1
    assert b.data.iloc[0, 4] == 0.00
    assert b.data.iloc[0, 5] == 350.00
    assert b.data.iloc[0, 6] == 133.15
    assert b.data.iloc[0, 7] == 0.00
    assert b.data.iloc[0, 8] == 350.00
    assert b.data.iloc[0, 9] == 133.15
    assert b.data.iloc[0, 10] == 0.00
    assert b.data.iloc[0, 11] == 350.00
    assert b.data.iloc[0, 12] == 133.15


def test_bloco_possiveis_ajustes_relgnl():
    m: MagicMock = mock_open(read_data="".join(MockPossiveisAjustesRelGNL))
    b = BlocoComandosUsinasAjustesTGRelgnl()
    with patch("builtins.open", m):
        with open("", "") as fp:
            b.read(fp)
    assert b.data.shape[0] == 27
    assert b.data.shape[1] == 8
    assert b.data.iloc[0, 0] == 86
    assert b.data.iloc[0, 1] == "SANTA CRUZ"
    assert b.data.iloc[0, 2] == 2
    assert b.data.iloc[0, 3] == "SE"
    assert b.data.iloc[0, 4] == "28/12/2019"
    assert b.data.iloc[0, 5] == 350.00
    assert b.data.iloc[0, 6] == 350.00
    assert b.data.iloc[0, 7] == 350.00


def test_bloco_possiveis_ajustes_re_relgnl():
    m: MagicMock = mock_open(read_data="".join(MockPossiveisAjustesRERelGNL))
    b = BlocoComandosUsinasAjustesRERelgnl()
    with patch("builtins.open", m):
        with open("", "") as fp:
            b.read(fp)
    assert b.data.shape[0] == 18
    assert b.data.shape[1] == 8
    assert b.data.iloc[0, 0] == 86
    assert b.data.iloc[0, 1] == "SANTA CRUZ"
    assert b.data.iloc[0, 2] == 2
    assert b.data.iloc[0, 3] == "SE"
    assert b.data.iloc[0, 4] == 1
    assert b.data.iloc[0, 5] == 350.00
    assert b.data.iloc[0, 6] == 350.00
    assert b.data.iloc[0, 7] == 350.00


def test_bloco_relatorio_operacao_relgnl():
    m: MagicMock = mock_open(read_data="".join(MockRelatorioOperacao))
    b = BlocoRelatorioOperacaoRelgnl()
    with patch("builtins.open", m):
        with open("", "") as fp:
            b.read(fp)

    assert b.data.shape[0] == 18
    assert b.data.shape[1] == 15
    assert b.data.iloc[0, 0] == 1
    assert b.data.iloc[0, 1] == 1
    assert b.data.iloc[0, 2] == 1.0
    assert b.data.iloc[0, 3] == "SE"
    assert b.data.iloc[0, 4] == "SANTA CRUZ"
    assert b.data.iloc[0, 5] == 2
    assert b.data.iloc[0, 6] == "Sem 10"
    assert b.data.iloc[0, 7] == "29/02/2020"
    assert b.data.iloc[0, 8] == 350.0
    assert b.data.iloc[0, 9] == 34.57
    assert b.data.iloc[0, 10] == 350.0
    assert b.data.iloc[0, 11] == 39.86
    assert b.data.iloc[0, 12] == 350.0
    assert b.data.iloc[0, 13] == 71.68
    assert b.data.iloc[0, 14] == 6674.8


def test_atributos_encontrados_relgnl():
    m: MagicMock = mock_open(read_data="".join(MockRelGNL))
    with patch("builtins.open", m):
        rel = Relgnl.read("./tests/mocks/arquivos/relgnl.py")
        assert rel.usinas_termicas is not None
        assert rel.comandos_usinas_registros_tg is not None
        assert rel.comandos_usinas_restricoes_eletricas is not None
        assert rel.relatorio_operacao_termica is not None


def test_atributos_nao_encontrados_relgnl():
    m: MagicMock = mock_open(read_data="".join(""))
    with patch("builtins.open", m):
        rel = Relgnl.read("./tests/mocks/arquivos/relgnl.py")
        assert rel.usinas_termicas is None
        assert rel.comandos_usinas_registros_tg is None
        assert rel.comandos_usinas_restricoes_eletricas is None
        assert rel.relatorio_operacao_termica is None


COLUNAS_ID_OPERACAO = [
    "estagio",
    "cenario",
    "probabilidade",
    "nome_submercado",
    "nome_usina",
    "lag",
    "semana",
    "data_inicio_semana",
]


def _le_bloco(bloco, linhas: list[str]):
    m: MagicMock = mock_open(read_data="".join(linhas))
    b = bloco()
    with patch("builtins.open", m):
        with open("", "") as fp:
            b.read(fp)
    return b


def _colunas_operacao(num_patamares: int) -> list[str]:
    return [
        f"{nome}_patamar_{p}"
        for p in range(1, num_patamares + 1)
        for nome in ("geracao", "duracao")
    ] + ["custo"]


def test_bloco_dados_termicas_relgnl_cinco_patamares() -> None:
    b = _le_bloco(BlocoDadosUsinasRelgnl, MockDadosTermicasGNL5Patamares)
    assert list(b.data.columns) == [
        "codigo_usina",
        "nome_usina",
        "nome_submercado",
        "estagio",
    ] + [
        f"{nome}_patamar_{p}"
        for p in range(1, 6)
        for nome in ("geracao_minima", "geracao_maxima", "custo")
    ]
    assert b.data["codigo_usina"].tolist() == [86, 86, 86]
    assert b.data["estagio"].tolist() == [1, 2, 3]
    assert b.data.iloc[0, 4:].tolist() == [0.0, 350.0, 133.15] * 3 + [
        11.0,
        12.0,
        13.0,
        21.0,
        22.0,
        23.0,
    ]


def test_bloco_dados_termicas_relgnl_separador_invalido() -> None:
    linhas = list(MockDadosTermicasGNL5Patamares)
    linhas[1] = linhas[1].replace("-------X", "", 1)
    with pytest.raises(ValueError, match="relgnl"):
        _le_bloco(BlocoDadosUsinasRelgnl, linhas)


def test_bloco_possiveis_ajustes_relgnl_cinco_patamares() -> None:
    b = _le_bloco(
        BlocoComandosUsinasAjustesTGRelgnl,
        MockPossiveisAjustesRelGNL5Patamares,
    )
    assert list(b.data.columns[5:]) == [f"patamar_{p}" for p in range(1, 6)]
    assert b.data.iloc[0, 5:].tolist() == [350.0, 350.0, 350.0, 444.0, 555.0]


def test_bloco_possiveis_ajustes_re_relgnl_cinco_patamares() -> None:
    b = _le_bloco(
        BlocoComandosUsinasAjustesRERelgnl,
        MockPossiveisAjustesRERelGNL5Patamares,
    )
    assert list(b.data.columns[5:]) == [f"patamar_{p}" for p in range(1, 6)]
    assert b.data.iloc[0, 5:].tolist() == [350.0, 350.0, 350.0, 444.0, 555.0]


def test_bloco_relatorio_operacao_relgnl_cinco_patamares() -> None:
    b = _le_bloco(BlocoRelatorioOperacaoRelgnl, MockRelatorioOperacao5Patamares)
    assert list(b.data.columns) == COLUNAS_ID_OPERACAO + _colunas_operacao(5)
    assert b.data.shape[0] == 12
    assert b.data.iloc[0, 8:].tolist() == [
        350.0,
        34.57,
        350.0,
        39.86,
        350.0,
        71.68,
        111.0,
        11.11,
        222.0,
        22.22,
        6674.8,
    ]
    assert b.data.iloc[0, 7] == "29/02/2020"
    assert b.data.iloc[11, 8:].tolist() == [
        204.0,
        172.84,
        204.0,
        199.28,
        204.0,
        358.38,
        333.0,
        77.77,
        444.0,
        88.88,
        28971.5,
    ]


def test_bloco_relatorio_operacao_relgnl_duracao_mensal() -> None:
    # Na linha MENSAL, uma duração de 100 h ou mais começa uma coluna à
    # esquerda do seu campo, no X da linha separadora.
    b = _le_bloco(BlocoRelatorioOperacaoRelgnl, MockRelatorioOperacao)
    mensal = b.data[b.data["semana"] == "MENSAL"]
    assert mensal["duracao_patamar_1"].tolist() == [172.84] * 3
    assert mensal["duracao_patamar_2"].tolist() == [199.28] * 3
    assert mensal["duracao_patamar_3"].tolist() == [358.38] * 3
    assert mensal["custo"].tolist() == [33373.8, 28971.5, 224265.6]


def test_bloco_relatorio_operacao_relgnl_patamares_diferentes() -> None:
    b = _le_bloco(
        BlocoRelatorioOperacaoRelgnl, MockRelatorioOperacaoPatamaresDiferentes
    )
    assert list(b.data.columns) == COLUNAS_ID_OPERACAO + _colunas_operacao(5)
    luiz = b.data[b.data["nome_usina"] == "LUIZORMELO"]
    assert luiz["geracao_patamar_3"].tolist() == [204.0] * 6
    assert luiz["geracao_patamar_4"].isna().all()
    assert luiz["duracao_patamar_5"].isna().all()
    assert luiz["custo"].tolist() == [5794.3] * 5 + [28971.5]


def test_bloco_relatorio_operacao_relgnl_separador_invalido() -> None:
    # Duas colunas a menos que as 4 fixas, as 2 de cada um dos 3 patamares do
    # cabeçalho e o custo
    linhas = list(MockRelatorioOperacao)
    linhas[5] = linhas[5].replace("-------X", "", 3)
    with pytest.raises(ValueError, match="relgnl"):
        _le_bloco(BlocoRelatorioOperacaoRelgnl, linhas)


def test_relatorio_operacao_relgnl_tabela_sem_data_inicio() -> None:
    # As tabelas dos estágios após o primeiro não têm a coluna da data de
    # início da semana.
    m: MagicMock = mock_open(read_data="".join(MockRelGNL))
    with patch("builtins.open", m):
        rel = Relgnl.read("./tests/mocks/arquivos/relgnl.py")
    df = rel.relatorio_operacao_termica
    linha = df[
        (df["estagio"] == 6)
        & (df["cenario"] == 1)
        & (df["nome_usina"] == "SANTA CRUZ")
    ].head(1)
    assert linha["semana"].tolist() == ["Mes  4"]
    assert linha["data_inicio_semana"].tolist() == [""]
    assert linha[_colunas_operacao(3)].values.tolist() == [
        [350.0, 202.93, 350.0, 162.32, 350.0, 365.25, 33738.2]
    ]
