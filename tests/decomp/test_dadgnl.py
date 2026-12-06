import pytest

from idecomp.decomp.modelos.dadgnl import TG, GL, GS, NL

from idecomp.decomp.dadgnl import Dadgnl

import inspect

from cfinterface.components.register import Register

import idecomp.decomp.modelos.dadgnl as modelos_dadgnl
from tests.mocks.mock_open import mock_open
from unittest.mock import MagicMock, patch

from tests.mocks.arquivos.dadgnl import (
    MockTG,
    MockGL,
    MockGS,
    MockNL,
    MockDadGNL,
    MockDadGNL5Patamares,
)


def test_registro_tg_dadgnl():
    m: MagicMock = mock_open(read_data="".join(MockTG))
    r = TG()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        86,
        1,
        "SANTA CRUZ",
        1,
        0.0,
        350.0,
        204.96,
        0.0,
        350.0,
        204.96,
        0.0,
        350.0,
        204.96,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 86
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.nome == "SANTA CRUZ"
    r.nome = "A"
    assert r.nome == "A"
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.inflexibilidade == [0.0, 0.0, 0.0]
    r.inflexibilidade = [999.0]
    assert r.inflexibilidade == [999.0]
    assert r.cvu == [204.96, 204.96, 204.96]
    r.cvu = [999.0, 999.0, 999.0]
    assert r.cvu == [999.0, 999.0, 999.0]
    assert r.disponibilidade == [350.0, 350.0, 350.0]
    r.disponibilidade = [0.0, 0.0, 0.0]
    assert r.disponibilidade == [0.0, 0.0, 0.0]


def test_registro_tg_dadgnl_custo_sem_ponto_decimal():
    # O custo é F10.2 no manual: escrito sem ponto decimal, "299" vale 2.99
    # para o DECOMP. As capacidades são F5.0 e são lidas como escritas.
    for linha, dados in [
        (
            "TG   86   1   ST.CRUZ NO 1       0  500    296.52    0  500    296.52    0  500    296.52",
            [0.0, 500.0, 296.52, 0.0, 500.0, 296.52, 0.0, 500.0, 296.52],
        ),
        (
            "TG  224   3   P. SERGIPE 1       01593.       299    01593.       299    01593.       299",
            [0.0, 1593.0, 2.99, 0.0, 1593.0, 2.99, 0.0, 1593.0, 2.99],
        ),
    ]:
        m: MagicMock = mock_open(read_data=linha)
        r = TG()
        with patch("builtins.open", m):
            with open("", "") as fp:
                r.read(fp)
        assert r.data[4:13] == dados
        m2: MagicMock = mock_open(read_data="")
        with patch("builtins.open", m2):
            with open("", "w") as fp:
                r.write(fp)
            escrita = "".join(c.args[0] for c in m2().write.call_args_list)
        for inicio in [39, 59, 79]:
            assert "." in escrita[inicio : inicio + 10]
        m3: MagicMock = mock_open(read_data=escrita)
        r2 = TG()
        with patch("builtins.open", m3):
            with open("", "") as fp:
                r2.read(fp)
        assert r2.data == r.data


def test_registro_gs_dadgnl():
    m: MagicMock = mock_open(read_data="".join(MockGS))
    r = GS()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        1,
        5,
    ]
    assert r.mes == 1
    r.mes = 0
    assert r.mes == 0
    assert r.semanas == 5
    r.semanas = 0
    assert r.semanas == 0


def test_registro_nl_dadgnl():
    m: MagicMock = mock_open(read_data="".join(MockNL))
    r = NL()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [86, 1, 2]
    assert r.codigo_usina == 86
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.lag == 2
    r.lag = 0
    assert r.lag == 0


def test_registro_gl_dadgnl():
    m: MagicMock = mock_open(read_data="".join(MockGL))
    r = GL()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [86, 1, 1, 0.0, 48, 0.0, 32, 0.0, 88, "29052021"]
    assert r.codigo_usina == 86
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.geracao == [0.0, 0.0, 0.0]
    r.geracao = [1.0, 1.0, 1.0]
    assert r.geracao == [1.0, 1.0, 1.0]
    assert r.duracao == [48, 32, 88]
    r.duracao = [0, 0, 0]
    assert r.duracao == [0, 0, 0]
    assert r.data_inicio == "29052021"
    r.data_inicio = ""
    assert r.data_inicio == ""


def test_campos_nao_encontrados_dadgnl():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        d = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
    assert d.tg(0, 0) is None
    assert d.gs(0) is None
    assert d.nl(0) is None
    assert d.gl(0, 0) is None


def test_campos_encontrados_dadgnl():
    m: MagicMock = mock_open(read_data="".join(MockDadGNL))
    with patch("builtins.open", m):
        d = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
    assert d.tg(86, 1) is not None
    assert d.gs(1) is not None
    assert d.nl(86) is not None
    assert d.gl(86, 1) is not None
    assert len(d.gl(df=True).columns) == 10


def test_eq_dadgnl():
    m: MagicMock = mock_open(read_data="".join(MockDadGNL))
    with patch("builtins.open", m):
        d1 = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
        d2 = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
        assert d1 == d2


def test_neq_dadgnl():
    m: MagicMock = mock_open(read_data="".join(MockDadGNL))
    with patch("builtins.open", m):
        d1 = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
        d2 = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
        d2.gs(1).semanas = 0
        assert d1 != d2


def test_leitura_escrita_dadgnl():
    m_leitura: MagicMock = mock_open(read_data="".join(MockDadGNL))
    with patch("builtins.open", m_leitura):
        d1 = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
    m_escrita: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m_escrita):
        d1.write("./tests/mocks/arquivos/dadgnl.py")
        # Recupera o que foi escrito
        chamadas = m_escrita.mock_calls
        linhas_escritas = [
            chamadas[i].args[0] for i in range(2, len(chamadas) - 1)
        ]
    m_releitura: MagicMock = mock_open(read_data="".join(linhas_escritas))
    with patch("builtins.open", m_releitura):
        d2 = Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")
        assert d1 == d2


def test_registros_modelados_dadgnl():
    # Todo registro modelado precisa estar em REGISTERS para ser lido
    registros = [
        c
        for _, c in inspect.getmembers(modelos_dadgnl, inspect.isclass)
        if issubclass(c, Register) and c.__module__ == modelos_dadgnl.__name__
    ]
    assert [r for r in registros if r not in Dadgnl.REGISTERS] == []


GERACOES_GL = [350.0, 340.0, 330.0, 320.0, 310.0]
DURACOES_GL = [60.0, 33.0, 75.0, 20.0, 12.0]


def _linha_gl(num_patamares: int, estagio: int = 2) -> str:
    # Linha GL como a idecomp escreve: cada patamar ocupa 15 colunas a
    # partir da coluna 20, e a data de início vem logo após o último.
    patamares = "".join(
        f"{g:10.2f}{d:5.0f}"
        for g, d in zip(
            GERACOES_GL[:num_patamares], DURACOES_GL[:num_patamares]
        )
    )
    return f"GL   86   1   {estagio:2d}   {patamares} 05062021\n"


def _le_gl(linha: str) -> GL:
    m: MagicMock = mock_open(read_data=linha)
    r = GL()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    return r


def _escreve_gl(r: GL) -> str:
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        with open("", "w") as fp:
            r.write(fp)
        return "".join(c.args[0] for c in m().write.call_args_list)


def _le_dadgnl(linhas: list[str]) -> Dadgnl:
    m: MagicMock = mock_open(read_data="".join(linhas))
    with patch("builtins.open", m):
        return Dadgnl.read("./tests/mocks/arquivos/dadgnl.py")


@pytest.mark.parametrize("num_patamares", [1, 2, 3, 4, 5])
def test_registro_gl_dadgnl_data_inicio_apos_ultimo_patamar(
    num_patamares: int,
) -> None:
    linha = _linha_gl(num_patamares)
    r = _le_gl(linha)
    assert r.geracao == GERACOES_GL[:num_patamares]
    assert r.duracao == DURACOES_GL[:num_patamares]
    assert r.data_inicio == "05062021"
    assert _escreve_gl(r) == linha


def test_registro_gl_dadgnl_campo_em_branco_mantem_posicao() -> None:
    # Obs. 5 do registro GL no manual: as durações das semanas após o
    # horizonte são calculadas pelo DECOMP e podem ficar em branco.
    linha = _linha_gl(5)
    for inicio, tamanho in [(34, 10), (59, 5), (89, 5)]:
        linha = linha[:inicio] + " " * tamanho + linha[inicio + tamanho :]
    r = _le_gl(linha)
    assert r.geracao == [350.0, None, 330.0, 320.0, 310.0]
    assert r.duracao == [60.0, 33.0, None, 20.0, None]
    assert r.data_inicio == "05062021"
    assert _escreve_gl(r) == linha


@pytest.mark.parametrize(
    "linha",
    [
        _linha_gl(3).replace(" 05062021", ""),
        _linha_gl(3).replace(" 05062021", "  05062021"),
        _linha_gl(3).replace(" 05062021", "     320."),
        _linha_gl(5).replace(" 05062021", f"{300.0:10.2f}{10.0:5.0f} 05062021"),
    ],
    ids=[
        "sem data",
        "data deslocada",
        "numero no lugar da data",
        "6 patamares",
    ],
)
def test_registro_gl_dadgnl_sem_data_inicio_apos_ultimo_patamar(
    linha: str,
) -> None:
    with pytest.raises(ValueError, match="Registro GL sem a data de início"):
        _le_gl(linha)


def test_gl_dadgnl_cinco_patamares() -> None:
    d = _le_dadgnl(MockDadGNL5Patamares)
    r = d.gl(224, 3, estagio=2)
    assert isinstance(r, GL)
    assert r.geracao == [0.0, 0.0, 500.0, 500.0, 500.0]
    assert r.duracao == [12.0, 15.0, 30.0, 40.0, 71.0]
    assert r.data_inicio == "06062026"
    df = d.gl(df=True)
    assert [c for c in df.columns if c.startswith("geracao")] == [
        f"geracao_{p}" for p in range(1, 6)
    ]
    assert df["duracao_5"].tolist() == [71.0] * 4
    assert df["data_inicio"].tolist() == [
        "30052026",
        "06062026",
        "30052026",
        "06062026",
    ]


def test_gl_dadgnl_patamares_diferentes_como_dataframe() -> None:
    d = _le_dadgnl([_linha_gl(3, estagio=1), _linha_gl(5, estagio=2)])
    df = d.gl(df=True)
    assert df["geracao_3"].tolist() == [330.0, 330.0]
    assert df["geracao_5"].isna().tolist() == [True, False]
    assert df["duracao_5"].tolist()[1] == 12.0


def test_leitura_escrita_dadgnl_cinco_patamares() -> None:
    d1 = _le_dadgnl(MockDadGNL5Patamares)
    m_escrita: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m_escrita):
        d1.write("./tests/mocks/arquivos/dadgnl.py")
        escrito = "".join(c.args[0] for c in m_escrita().write.call_args_list)
    linhas_gl = [
        linha for linha in MockDadGNL5Patamares if linha.startswith("GL")
    ]
    assert [
        linha
        for linha in escrito.splitlines(keepends=True)
        if linha.startswith("GL")
    ] == linhas_gl
    assert _le_dadgnl([escrito]) == d1
