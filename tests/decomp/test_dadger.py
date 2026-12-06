from idecomp.decomp.modelos.dadger import (
    EA,
    ES,
    QI,
    TE,
    SB,
    UH,
    CT,
    UE,
    DP,
    PQ,
    CD,
    RI,
    IA,
    TX,
    GP,
    NI,
    DT,
    MP,
    MT,
    FD,
    VE,
    RE,
    LU,
    FU,
    FE,
    FI,
    FT,
    VI,
    PD,
    PU,
    RC,
    PE,
    TS,
    PV,
    CX,
    FA,
    VT,
    CS,
    ACJUSMED,
    ACCOTVOL,
    ACCOTARE,
    ACCOTVAZ,
    ACNUMJUS,
    ACVOLMIN,
    ACCOFEVA,
    ACNUMPOS,
    ACVSVERT,
    ACVMDESV,
    ACDESVIO,
    ACJUSENA,
    ACVAZMIN,
    ACNPOSNW,
    ACVERTJU,
    ACNUMCON,
    ACNUMMAQ,
    ACPOTEFE,
    ACPROESP,
    ACALTEFE,
    FP,
    IR,
    CI,
    CE,
    FC,
    TI,
    RQ,
    EZ,
    HV,
    LV,
    CV,
    HQ,
    HA,
    LA,
    CA,
    LQ,
    CQ,
    AR,
    EV,
    HE,
    CM,
    FJ,
    VL,
    VA,
    VU,
    DA,
    VM,
    DF,
)

import inspect

import numpy as np
import pytest
from cfinterface.components.defaultregister import DefaultRegister
from cfinterface.components.register import Register

import idecomp.decomp.modelos.dadger as modelos_dadger
from idecomp.decomp.dadger import Dadger

from tests.mocks.mock_open import mock_open
from unittest.mock import MagicMock, patch

from tests.mocks.arquivos.dadger import (
    MockEA,
    MockES,
    MockQI,
    MockTE,
    MockSB,
    MockUH,
    MockCT,
    MockUE,
    MockDP,
    MockPQ,
    MockCD,
    MockRI,
    MockIA,
    MockTX,
    MockGP,
    MockNI,
    MockDT,
    MockMP,
    MockMT,
    MockFD,
    MockVE,
    MockRE,
    MockLU,
    MockFU,
    MockFI,
    MockFT,
    MockFE,
    MockVI,
    MockPD,
    MockPU,
    MockRC,
    MockPE,
    MockTS,
    MockPV,
    MockCX,
    MockFA,
    MockVT,
    MockCS,
    MockACJUSMED,
    MockACCOTVOL,
    MockACCOTARE,
    MockACNUMJUS,
    MockACVOLMIN,
    MockACCOFEVA,
    MockACNUMPOS,
    MockACVSVERT,
    MockACVMDESV,
    MockACDESVIO,
    MockACJUSENA,
    MockACVAZMIN,
    MockACNPOSNW,
    MockACVERTJU,
    MockACNUMCON,
    MockACNUMMAQ,
    MockACPOTEFE,
    MockACALTEFE,
    MockFP,
    MockIR,
    MockCI,
    MockCE,
    MockFC,
    MockTI,
    MockRQ,
    MockEZ,
    MockHV,
    MockLV,
    MockCV,
    MockHQ,
    MockLQ,
    MockCQ,
    MockHA,
    MockLA,
    MockCA,
    MockAR,
    MockEV,
    MockHE,
    MockCM,
    MockFJ,
    MockVL,
    MockVU,
    MockVA,
    MockDA,
    MockVM,
    MockDF,
    MockDadger,
    MockDadgerEnchimento,
)


def _le_registro(classe, linha):
    m: MagicMock = mock_open(read_data=linha)
    r = classe()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    return r


def _escreve_registro(r) -> str:
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        with open("", "w") as fp:
            r.write(fp)
        return "".join(c.args[0] for c in m().write.call_args_list)


def _substitui_campo(linha: str, inicio: int, tamanho: int, texto: str) -> str:
    linha = linha.ljust(inicio + tamanho)
    return linha[:inicio] + texto.rjust(tamanho) + linha[inicio + tamanho :]


def _verifica_custos_f10_2(classe, linha, inicios, indices):
    # Os custos são F10.2 no manual: sem ponto decimal, os 2 últimos
    # dígitos são a parte fracionária, como o DECOMP lê o campo.
    for texto, valor in [
        ("299", 2.99),
        ("299.", 299.0),
        ("-299", -2.99),
        ("29 9", 2.99),
        ("", None),
    ]:
        r = _le_registro(classe, _substitui_campo(linha, inicios[0], 10, texto))
        assert r.data[indices[0]] == valor, texto
    for inicio in inicios:
        linha = _substitui_campo(linha, inicio, 10, "299")
    r = _le_registro(classe, linha)
    assert [r.data[i] for i in indices] == [2.99] * len(indices)
    escrita = _escreve_registro(r)
    for inicio in inicios:
        assert escrita[inicio : inicio + 10] == "      2.99"
    assert _le_registro(classe, escrita).data == r.data


def test_registro_te_dadger():
    m: MagicMock = mock_open(read_data="".join(MockTE))
    r = TE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    titulo = (
        "PMO - JANEIRO/20 - FEVEREIRO/20 - REV 0 - FCF COM CVAR - 12 REE - "
        + "VALOR ESPERADO"
    )
    assert r.data == [titulo]
    assert r.titulo == titulo
    r.titulo = "Teste123"
    assert r.titulo == "Teste123"


def test_registro_sb_dadger():
    m: MagicMock = mock_open(read_data="".join(MockSB))
    r = SB()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [1, "SE"]
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.nome_submercado == "SE"
    r.nome_submercado = "AB"
    assert r.nome_submercado == "AB"


def test_registro_uh_dadger():
    m: MagicMock = mock_open(read_data="".join(MockUH))
    r = UH()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [1, 10, 25.29, None, 1, None, None, None, None, ""]
    assert r.codigo_usina == 1
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.codigo_ree == 10
    r.codigo_ree = 0
    assert r.codigo_ree == 0
    assert r.evaporacao == 1
    r.evaporacao = 0
    assert r.evaporacao == 0
    assert r.volume_inicial == 25.29
    r.volume_inicial = 0
    assert r.volume_inicial == 0
    assert r.configuracao_newave == ""
    r.configuracao_newave = "NW"
    assert r.configuracao_newave == "NW"


def test_registro_ct_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCT))
    r = CT()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        13,
        1,
        "ANGRA 2",
        1,
        1350.0,
        1350.0,
        20.12,
        1350.0,
        1350.0,
        20.12,
        1350.0,
        1350.0,
        20.12,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 13
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.nome_usina == "ANGRA 2"
    r.nome_usina = "A"
    assert r.nome_usina == "A"
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.inflexibilidade == [1350.0, 1350.0, 1350.0]
    r.inflexibilidade = [999.0]
    assert r.inflexibilidade == [999.0]
    assert r.cvu == [20.12, 20.12, 20.12]
    r.cvu = [999.0, 999.0, 999.0]
    assert r.cvu == [999.0, 999.0, 999.0]
    assert r.disponibilidade == [1350.0, 1350.0, 1350.0]
    r.disponibilidade = [999.0, 999.0, 999.0, 999.0]
    assert r.disponibilidade == [999.0, 999.0, 999.0, 999.0]


def test_registro_ue_dadger():
    m: MagicMock = mock_open(read_data="".join(MockUE))
    r = UE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        1,
        1,
        "Sta Cecilia",
        181,
        125,
        0.0,
        160.0,
        0.2,
    ]
    assert r.codigo_usina == 1
    assert r.codigo_submercado == 1
    assert r.nome_usina == "Sta Cecilia"
    assert r.codigo_usina_montante == 181
    assert r.codigo_usina_jusante == 125
    assert r.vazao_minima_bombeavel == 0.0
    assert r.vazao_maxima_bombeavel == 160.0
    assert r.taxa_consumo == 0.2


def test_registro_dp_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDP))
    r = DP()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        1,
        1,
        3,
        45078.0,
        32.0,
        41680.0,
        41.0,
        33894.0,
        95.0,
        None,
        None,
        None,
        None,
    ]
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.numero_patamares == 3
    r.numero_patamares = 0
    assert r.numero_patamares == 0
    assert r.carga == [45078.0, 41680.0, 33894.0]
    r.carga = [0]
    assert r.carga == [0]
    assert r.duracao == [32.0, 41.0, 95.0]
    r.duracao = [0, 0, 0, 0]
    assert r.duracao == [0, 0, 0, 0]


def test_registro_pq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockPQ))
    r = PQ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == ["SECO_PCH", 1, 1, 2527, 2553, 2503, None, None, None]
    assert r.nome == "SECO_PCH"
    r.nome = "TESTE"
    assert r.nome == "TESTE"
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.geracao == [2527.0, 2553.0, 2503.0]
    r.geracao = [0]
    assert r.geracao == [0]


def test_registro_cd_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCD))
    r = CD()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        1,
        1,
        "1PDEF",
        1,
        100,
        5249.34,
        100,
        5249.34,
        100,
        5249.34,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_curva == 1
    r.codigo_curva = 0
    assert r.codigo_curva == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.nome_curva == "1PDEF"
    r.nome_curva = "ABCD"
    assert r.nome_curva == "ABCD"
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.limite_superior == [100, 100, 100]
    r.limite_superior = [0]
    assert r.limite_superior == [0]
    assert r.custo == [5249.34, 5249.34, 5249.34]
    r.custo = [0, 0, 0, 0]
    assert r.custo == [0, 0, 0, 0]


def test_registro_ri_dadger():
    m: MagicMock = mock_open(read_data="".join(MockRI))
    r = RI()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        66,
        1,
        1,
        1680,
        7000,
        5079,
        7000,
        3179,
        1680,
        7000,
        4418,
        7000,
        2518,
        1680,
        7000,
        3474,
        7000,
        1574,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 66
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.geracao_minima_60_hz == [1680, 1680, 1680, None, None]
    r.geracao_minima_60_hz = [None, None, None, None, None]
    assert r.geracao_minima_60_hz == [None, None, None, None, None]
    assert r.geracao_maxima_60_hz == [7000, 7000, 7000, None, None]
    r.geracao_maxima_60_hz = [None, None, None, None, None]
    assert r.geracao_maxima_60_hz == [None, None, None, None, None]
    assert r.geracao_minima_50_hz == [5079, 4418, 3474, None, None]
    r.geracao_minima_50_hz = [None, None, None, None, None]
    assert r.geracao_minima_50_hz == [None, None, None, None, None]
    assert r.geracao_maxima_50_hz == [7000, 7000, 7000, None, None]
    r.geracao_maxima_50_hz = [None, None, None, None, None]
    assert r.geracao_maxima_50_hz == [None, None, None, None, None]
    assert r.carga_ande == [3179, 2518, 1574, None, None]
    r.carga_ande = [None, None, None, None, None]
    assert r.carga_ande == [None, None, None, None, None]


def test_registro_ia_dadger():
    m: MagicMock = mock_open(read_data="".join(MockIA))
    r = IA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        1,
        "NE",
        "FC",
        None,
        4200,
        5500,
        4200,
        5500,
        4200,
        5500,
        None,
        None,
        None,
        None,
    ]
    assert r.limite_de_para == [4200, 4200, 4200, None, None]
    r.limite_de_para = [None, None, None, None, None]
    assert r.limite_de_para == [None, None, None, None, None]
    assert r.limite_para_de == [5500, 5500, 5500, None, None]
    r.limite_para_de = [None, None, None, None, None]
    assert r.limite_para_de == [None, None, None, None, None]


def test_escrita_ia_limites_fracionarios_dadger():
    r = IA()
    r.estagio = 1
    r.nome_submercado_de = "SE"
    r.nome_submercado_para = "SU"
    r.limite_de_para = [6800.5, None, None, None, None]
    r.limite_para_de = [9800.25, None, None, None, None]
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        with open("", "w") as fp:
            r.write(fp)
        linha = m().write.call_args.args[0]
    m2: MagicMock = mock_open(read_data=linha)
    r2 = IA()
    with patch("builtins.open", m2):
        with open("", "") as fp:
            r2.read(fp)
    assert r2.limite_de_para[0] == 6800.5
    assert r2.limite_para_de[0] == 9800.25


def test_registro_tx_dadger():
    m: MagicMock = mock_open(read_data="".join(MockTX))
    r = TX()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [12.0]
    assert r.taxa == 12.0
    r.taxa = 0
    assert r.taxa == 0


def test_registro_gp_dadger():
    m: MagicMock = mock_open(read_data="".join(MockGP))
    r = GP()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [0.001]
    assert r.gap == 0.001
    r.gap = 0
    assert r.gap == 0


def test_registro_ni_dadger():
    m: MagicMock = mock_open(read_data="".join(MockNI))
    r = NI()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [200, None]
    assert r.iteracoes == 200
    r.iteracoes = 0
    assert r.iteracoes == 0
    assert r.tipo_limite is None
    r.tipo_limite = 1
    assert r.tipo_limite == 1


def test_registro_dt_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDT))
    r = DT()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [28, 12, 2019]
    assert r.dia == 28
    r.dia = 0
    assert r.dia == 0
    assert r.mes == 12
    r.mes = 0
    assert r.mes == 0
    assert r.ano == 2019
    r.ano = 0
    assert r.ano == 0


def test_registro_mp_dadger():
    m: MagicMock = mock_open(read_data="".join(MockMP))
    r = MP()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        119,
        None,
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 119
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.frequencia is None
    r.frequencia = 50
    assert r.frequencia == 50
    assert r.manutencao == [
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
    ]
    r.manutencao = [1.0, 1.0]
    assert r.manutencao == [1.0, 1.0]


def test_registro_vm_dadger():
    m: MagicMock = mock_open(read_data="".join(MockVM))
    r = VM()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [301] + [80.0] * 6 + [None] * 18
    assert r.codigo_usina == 301
    r.codigo_usina = 302
    assert r.codigo_usina == 302
    assert r.taxa_enchimento == [80.0] * 6
    taxas = [45.0, 45.0]
    r.taxa_enchimento = taxas
    assert r.taxa_enchimento == [45.0, 45.0]
    assert taxas == [45.0, 45.0]
    assert len(r.data) == 25


LISTAS_POR_POSICAO = [
    # Registro, propriedade e trecho de data com a lista.
    (CT, "inflexibilidade", slice(4, None, 3)),
    (CT, "disponibilidade", slice(5, None, 3)),
    (CT, "cvu", slice(6, None, 3)),
    (DP, "carga", slice(3, None, 2)),
    (DP, "duracao", slice(4, None, 2)),
    (PQ, "geracao", slice(3, 8)),
    (CD, "limite_superior", slice(4, None, 2)),
    (CD, "custo", slice(5, None, 2)),
    (MP, "manutencao", slice(2, None)),
    (MT, "manutencao", slice(2, None)),
    (FD, "fator", slice(2, None)),
    (VE, "volume", slice(1, None)),
    (VM, "taxa_enchimento", slice(1, None)),
    (DF, "vazao_defluente_minima", slice(1, None)),
    (VI, "vazao", slice(2, None)),
    (EA, "ena", slice(1, None)),
    (ES, "ena", slice(2, None)),
    (QI, "vazao", slice(1, None)),
    (TI, "taxa", slice(1, None)),
    (RQ, "vazao", slice(1, None)),
]


@pytest.mark.parametrize(
    "classe, propriedade, trecho",
    LISTAS_POR_POSICAO,
    ids=[f"{c.__name__}.{p}" for c, p, _ in LISTAS_POR_POSICAO],
)
def test_lista_mantem_posicao_de_campo_em_branco(classe, propriedade, trecho):
    # Um campo em branco antes do último valor é None na sua posição, para
    # que os valores seguintes não mudem de estágio (ou patamar). Os
    # brancos ao final não entram na lista.
    r = classe()
    r.data = [float(i) for i in range(len(r.data))]
    indices = list(range(len(r.data)))[trecho]
    assert len(indices) >= 4
    r.data[indices[1]] = None
    for i in indices[-2:]:
        r.data[i] = None
    esperado = [r.data[i] for i in indices[:-2]]
    assert getattr(r, propriedade) == esperado
    assert esperado[1] is None

    setattr(r, propriedade, [1.0, None, 3.0])
    assert getattr(r, propriedade) == [1.0, None, 3.0]
    assert [r.data[i] for i in indices[:3]] == [1.0, None, 3.0]


@pytest.mark.parametrize(
    "classe, propriedade",
    [(VM, "taxa_enchimento"), (DF, "vazao_defluente_minima")],
)
def test_registro_vm_df_dadger_estagio_em_branco(classe, propriedade):
    # O DECOMP lê o estágio 3 em branco como zero; a idecomp o mantém como
    # None, sem deslocar os estágios 4 a 6.
    linha = classe.IDENTIFIER + "301    80.  80.       80.  80.  80."
    m: MagicMock = mock_open(read_data=linha)
    r = classe()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert getattr(r, propriedade) == [80.0, 80.0, None, 80.0, 80.0, 80.0]


def test_vm_df_dadger_estagio_em_branco_como_dataframe():
    d = _le_dadger(
        [
            "VM  301    80.  80.       80.  80.  80.\n",
            "DF  301    12.  12.       12.  12.  12.\n",
        ]
    )

    df_vm = d.vm(df=True)
    assert df_vm.columns.tolist() == ["codigo_usina"] + [
        f"taxa_enchimento_{i}" for i in range(1, 7)
    ]
    assert np.isnan(df_vm.at[0, "taxa_enchimento_3"])
    assert df_vm.at[0, "taxa_enchimento_4"] == 80.0
    df_df = d.df_(df=True)
    assert np.isnan(df_df.at[0, "vazao_defluente_minima_3"])
    assert df_df.at[0, "vazao_defluente_minima_4"] == 12.0


def test_leitura_escrita_vm_df_dadger_estagio_em_branco():
    linhas = [
        "VM  301    80.  80.       80.  80.  80.\n",
        "DF  301    12.  12.       12.  12.  12.\n",
    ]
    d = _le_dadger(linhas)
    escrito = _escreve_dadger(d)

    assert [linha.rstrip() for linha in escrito.split("\n")[:-1]] == [
        "VM  301  80.0080.00     80.0080.0080.00",
        "DF  301  12.0012.00     12.0012.0012.00",
    ]
    assert _le_dadger([escrito]) == d
    assert _compara_leitura_decomp("".join(linhas), escrito).empty


def test_escrita_vm_dadger_estagio_em_branco_pelo_setter():
    d = _le_dadger(["VM  301    80.  80.  80.\n"])
    d.vm(301).taxa_enchimento = [80.0, None, 45.0]
    escrito = _escreve_dadger(d)

    assert escrito.rstrip() == "VM  301  80.00     45.00"
    assert _le_dadger([escrito]).vm(301).taxa_enchimento == [80.0, None, 45.0]


def test_registro_df_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDF))
    r = DF()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [301] + [12.0] * 6 + [None] * 18
    assert r.codigo_usina == 301
    r.codigo_usina = 302
    assert r.codigo_usina == 302
    assert r.vazao_defluente_minima == [12.0] * 6
    r.vazao_defluente_minima = [7.5, 7.5, 7.5]
    assert r.vazao_defluente_minima == [7.5, 7.5, 7.5]
    assert len(r.data) == 25


def test_registro_mt_dadger():
    m: MagicMock = mock_open(read_data="".join(MockMT))
    r = MT()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        4,
        1,
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
    ]

    assert r.codigo_usina == 4
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 2
    assert r.codigo_submercado == 2
    assert r.manutencao == [
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
    ]
    r.manutencao = [1.0, 1.0]
    assert r.manutencao == [1.0, 1.0]


def test_registro_fd_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFD))
    r = FD()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        66,
        50,
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        0.947,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 66
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.frequencia == 50
    r.frequencia = 60
    assert r.frequencia == 60
    assert r.fator == [
        1.0,
        1.0,
        1.0,
        1.0,
        1.0,
        0.947,
    ]
    r.fator = [1.0, 1.0]
    assert r.fator == [1.0, 1.0]


def test_registro_ve_dadger():
    m: MagicMock = mock_open(read_data="".join(MockVE))
    r = VE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        24,
        95.41,
        97.01,
        97.01,
        97.01,
        97.83,
        99.18,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 24
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.volume == [
        95.41,
        97.01,
        97.01,
        97.01,
        97.83,
        99.18,
    ]
    r.volume = [0]
    assert r.volume == [
        0,
    ]


def test_registro_re_dadger():
    m: MagicMock = mock_open(read_data="".join(MockRE))
    r = RE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [5, 1, 6]
    assert r.codigo_restricao == 5
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio_inicial == 1
    r.estagio_inicial = 0
    assert r.estagio_inicial == 0
    assert r.estagio_final == 6
    r.estagio_final = 0
    assert r.estagio_final == 0


def test_registro_lu_dadger():
    m: MagicMock = mock_open(read_data="".join(MockLU))
    r = LU()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [21, 1, 50, 212, 50, 212, 50, 212, None, None, None, None]
    assert r.codigo_restricao == 21
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.limite_inferior == [50, 50, 50, None, None]
    r.limite_inferior = [0, 0]
    assert r.limite_inferior == [0, 0, None, None, None]
    assert r.limite_superior == [212, 212, 212, None, None]
    r.limite_superior = [0, 0, 0, 0]
    assert r.limite_superior == [0, 0, 0, 0, None]


def test_registro_fu_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFU))
    r = FU()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [43, 1, 47, 1, None]
    assert r.codigo_restricao == 43
    assert r.estagio == 1
    assert r.codigo_usina == 47
    assert r.coeficiente == 1
    assert r.frequencia is None


def test_registro_fi_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFI))
    r = FI()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [417, 1, "NE", "SE", 1]
    assert r.codigo_restricao == 417
    assert r.estagio == 1
    assert r.codigo_submercado_de == "NE"
    assert r.codigo_submercado_para == "SE"
    assert r.coeficiente == 1


def test_registro_ft_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFT))
    r = FT()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [449, 1, 310, 4, 1]
    assert r.codigo_restricao == 449
    assert r.estagio == 1
    assert r.codigo_usina == 310
    assert r.codigo_submercado == 4
    assert r.coeficiente == 1


def test_registro_fe_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFE))
    r = FE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [449, 1, 1, 2, 0.5]
    assert r.codigo_restricao == 449
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.numero_contrato == 1
    r.numero_contrato = 0
    assert r.numero_contrato == 0
    assert r.codigo_submercado == 2
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.coeficiente == 0.5
    r.coeficiente = -1
    assert r.coeficiente == -1


def test_registro_vi_dadger():
    m: MagicMock = mock_open(read_data="".join(MockVI))
    r = VI()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        156,
        360,
        296,
        296,
        293,
        328,
        455,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 156
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.duracao == 360
    r.duracao = 0
    assert r.duracao == 0
    assert r.vazao == [
        296,
        296,
        293,
        328,
        455,
    ]
    r.vazao = [0]
    assert r.vazao == [0]


def test_registro_acjusmed_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACJUSMED))
    r = ACJUSMED()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        285,
        73.47,
        "JAN",
        1,
        2020,
    ]
    assert r.codigo_usina == 285
    r.codigo_usina = 20
    assert r.codigo_usina == 20
    assert r.cota == 73.47
    r.cota = 55.0
    assert r.cota == 55.0
    assert r.mes == "JAN"
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana == 1
    r.semana = 5
    assert r.semana == 5
    assert r.ano == 2020
    r.ano = 2022
    assert r.ano == 2022


def test_registro_accotvol_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACCOTVOL))
    r = ACCOTVOL()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        285,
        1,
        90.0,
        "JAN",
        1,
        2020,
    ]
    assert r.codigo_usina == 285
    r.codigo_usina = 10
    assert r.codigo_usina == 10
    assert r.ordem == 1
    r.ordem = 2
    assert r.ordem == 2
    assert r.coeficiente == 90.0
    r.coeficiente = 3.14
    assert r.coeficiente == 3.14
    assert r.mes == "JAN"
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana == 1
    r.semana = 5
    assert r.semana == 5
    assert r.ano == 2020
    r.ano = 2022
    assert r.ano == 2022


def test_registro_accotare_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACCOTARE))
    r = ACCOTARE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        285,
        1,
        3211416.0,
        "JAN",
        1,
        2020,
    ]
    assert r.codigo_usina == 285
    r.codigo_usina = 10
    assert r.codigo_usina == 10
    assert r.ordem == 1
    r.ordem = 2
    assert r.ordem == 2
    assert r.coeficiente == 3211416.0
    r.coeficiente = 3.14
    assert r.coeficiente == 3.14
    assert r.mes == "JAN"
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana == 1
    r.semana = 5
    assert r.semana == 5
    assert r.ano == 2020
    r.ano = 2022
    assert r.ano == 2022


def test_registro_ac_coeficientes_dadger_decimais_implicitos():
    # Os coeficientes dos polinômios são E15.8 no manual: sem ponto
    # decimal, os 8 últimos dígitos são a parte fracionária.
    for classe, linha, indice in [
        (ACCOTVOL, "AC  285  COTVOL        1      123456789", 2),
        (ACCOTARE, "AC  285  COTARE        1      123456789", 2),
        (ACCOTVAZ, "AC  285  COTVAZ        1    2      123456789", 3),
    ]:
        r = _le_registro(classe, linha)
        assert r.data[indice] == 1.23456789, linha
        r = _le_registro(classe, linha.replace("123456789", "1.2345E+2"))
        assert r.data[indice] == 123.45, linha


def test_leitura_escrita_ac_coeficientes_dadger():
    # Os coeficientes de ordem mais alta dos polinômios são pequenos e não
    # podem ser zerados na escrita.
    for classe, linha, indice in [
        (ACCOTVOL, "AC  285  COTVOL        3  -1.234567E-06", 2),
        (ACCOTARE, "AC  285  COTARE        3  -1.234567E-06", 2),
        (ACCOTVAZ, "AC  285  COTVAZ        1    3  -1.234567E-06", 3),
        (ACCOTVOL, "AC  285  COTVOL        1         256.72", 2),
    ]:
        r = _le_registro(classe, linha)
        escrita = _escreve_registro(r)
        assert _le_registro(classe, escrita).data[indice] == r.data[indice], (
            escrita
        )


def test_registro_acvolmin_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACVOLMIN))
    r = ACVOLMIN()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [34, 15563, "", None, None]
    assert r.codigo_usina == 34
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.volume == 15563
    r.volume = 50.5
    assert r.volume == 50.5
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_accofeva_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACCOFEVA))
    r = ACCOFEVA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [95, 10, 0, "", None, None]
    assert r.codigo_usina == 95
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.mes_coeficiente == 10
    r.mes_coeficiente = 5
    assert r.mes_coeficiente == 5
    assert r.coeficiente == 0
    r.coeficiente = 5
    assert r.coeficiente == 5
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acnumpos_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACNUMPOS))
    r = ACNUMPOS()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [119, 300, "", None, None]
    assert r.codigo_usina == 119
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.codigo_posto == 300
    r.codigo_posto = 50
    assert r.codigo_posto == 50
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acvsvert_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACVSVERT))
    r = ACVSVERT()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [117, 144.14, "", None, None]
    assert r.codigo_usina == 117
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.volume == 144.14
    r.volume = 50
    assert r.volume == 50
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acvmdesv_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACVMDESV))
    r = ACVMDESV()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [124, 102.0, "", None, None]
    assert r.codigo_usina == 124
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.volume == 102
    r.volume = 50
    assert r.volume == 50
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acnumjus_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACNUMJUS))
    r = ACNUMJUS()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [117, 108.0, "", None, None]
    assert r.codigo_usina == 117
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.codigo_usina_jusante == 108.0
    r.codigo_usina_jusante = 50
    assert r.codigo_usina_jusante == 50
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acdesvio_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACDESVIO))
    r = ACDESVIO()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [118, 119, 100.0, "", None, None]
    assert r.codigo_usina == 118
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.codigo_usina_jusante == 119
    r.codigo_usina_jusante = 50
    assert r.codigo_usina_jusante == 50
    assert r.limite_vazao == 100.0
    r.limite_vazao = 50.0
    assert r.limite_vazao == 50.0
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acjusena_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACJUSENA))
    r = ACJUSENA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [172, 176, "", None, None]
    assert r.codigo_usina == 172
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.codigo_usina_jusante == 176
    r.codigo_usina_jusante = 50
    assert r.codigo_usina_jusante == 50
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acvazmin_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACVAZMIN))
    r = ACVAZMIN()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [4, 0, "", None, None]
    assert r.codigo_usina == 4
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.vazao == 0
    r.vazao = 50
    assert r.vazao == 50
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acnposnw_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACNPOSNW))
    r = ACNPOSNW()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [43, 43, "", None, None]
    assert r.codigo_usina == 43
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.codigo_posto == 43
    r.codigo_posto = 50
    assert r.codigo_posto == 50
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acvertju_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACVERTJU))
    r = ACVERTJU()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [103, 1, "", None, None]
    assert r.codigo_usina == 103
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.considera_influencia == 1
    r.considera_influencia = 0
    assert r.considera_influencia == 0
    assert r.mes == ""
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana is None
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acnumcon_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACNUMCON))
    r = ACNUMCON()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [275, 2, "JAN", 1, None]
    assert r.codigo_usina == 275
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.numero_conjuntos == 2
    r.numero_conjuntos = 0
    assert r.numero_conjuntos == 0
    assert r.mes == "JAN"
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana == 1
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acnummaq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACNUMMAQ))
    r = ACNUMMAQ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [275, 1, 2, "JAN", 1, None]
    assert r.codigo_usina == 275
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.indice_conjunto == 1
    r.indice_conjunto = 0
    assert r.indice_conjunto == 0
    assert r.numero_maquinas == 2
    r.numero_maquinas = 0
    assert r.numero_maquinas == 0
    assert r.mes == "JAN"
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana == 1
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acpotefe_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACPOTEFE))
    r = ACPOTEFE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [275, 1, 22.5, "JAN", 1, None]
    assert r.codigo_usina == 275
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.indice_conjunto == 1
    r.indice_conjunto = 0
    assert r.indice_conjunto == 0
    assert r.potencia == 22.5
    r.potencia = 0
    assert r.potencia == 0
    assert r.mes == "JAN"
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana == 1
    r.semana = 5
    assert r.semana == 5
    assert r.ano is None
    r.ano = 2022
    assert r.ano == 2022


def test_registro_acaltefe_dadger():
    m: MagicMock = mock_open(read_data="".join(MockACALTEFE))
    r = ACALTEFE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [154, 1, 76.7, "AGO", 1, 2025]
    assert r.codigo_usina == 154
    r.codigo_usina = 40
    assert r.codigo_usina == 40
    assert r.indice_conjunto == 1
    r.indice_conjunto = 2
    assert r.indice_conjunto == 2
    assert r.altura == 76.7
    r.altura = 45.3
    assert r.altura == 45.3
    assert r.mes == "AGO"
    r.mes = "DEZ"
    assert r.mes == "DEZ"
    assert r.semana == 1
    r.semana = 5
    assert r.semana == 5
    assert r.ano == 2025
    r.ano = 2022
    assert r.ano == 2022


def test_leitura_escrita_acaltefe_dadger():
    r = _le_registro(ACALTEFE, MockACALTEFE)
    assert _escreve_registro(r) == MockACALTEFE + "\n"


def test_registro_fp_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFP))
    r = FP()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [999, 1, 0, 5, 0, 100, 0, 5, 20, 20, None, None, 0]
    assert r.codigo_usina == 999
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.tipo_entrada_janela_turbinamento == 0
    r.tipo_entrada_janela_turbinamento = 1
    assert r.tipo_entrada_janela_turbinamento == 1
    assert r.numero_pontos_turbinamento == 5
    r.numero_pontos_turbinamento = 1
    assert r.numero_pontos_turbinamento == 1
    assert r.limite_inferior_janela_turbinamento == 0
    r.limite_inferior_janela_turbinamento = 1
    assert r.limite_inferior_janela_turbinamento == 1
    assert r.limite_superior_janela_turbinamento == 100
    r.limite_superior_janela_turbinamento = 0
    assert r.limite_superior_janela_turbinamento == 0
    assert r.tipo_entrada_janela_volume == 0
    r.tipo_entrada_janela_volume = 1
    assert r.tipo_entrada_janela_volume == 1
    assert r.numero_pontos_volume == 5
    r.numero_pontos_volume = 0
    assert r.numero_pontos_volume == 0
    assert r.limite_inferior_janela_volume == 20
    r.limite_inferior_janela_volume = 1
    assert r.limite_inferior_janela_volume == 1
    assert r.limite_superior_janela_volume == 20
    r.limite_superior_janela_volume = 0
    assert r.limite_superior_janela_volume == 0


def test_registro_ir_dadger():
    m: MagicMock = mock_open(read_data="".join(MockIR))
    r = IR()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == ["NORMAL", 17, 61, None]
    assert r.tipo == "NORMAL"
    r.tipo = "ABC"
    assert r.tipo == "ABC"


def test_registro_ct_dadger_custo_sem_ponto_decimal():
    _verifica_custos_f10_2(
        CT, MockCT, [39, 59, 79, 99, 119], [6, 9, 12, 15, 18]
    )


def test_registro_cd_dadger_custo_sem_ponto_decimal():
    _verifica_custos_f10_2(CD, MockCD, [34, 49, 64, 79, 94], [5, 7, 9, 11, 13])


def test_registro_ci_dadger_custo_sem_ponto_decimal():
    _verifica_custos_f10_2(CI, MockCI, [39, 59, 79], [6, 9, 12])


def test_registro_ce_dadger_custo_sem_ponto_decimal():
    _verifica_custos_f10_2(CE, MockCE, [39, 59, 79], [6, 9, 12])


def _verifica_reescrita(classe, linha):
    # A linha é reescrita como está, nas colunas do manual.
    r = _le_registro(classe, linha)
    assert _escreve_registro(r).rstrip() == linha.rstrip()
    return r


def test_registro_te_dadger_titulo_com_80_caracteres():
    # O título é A80 no manual, nas colunas 5-84.
    r = _verifica_reescrita(TE, MockTE)
    assert r.titulo == MockTE[4:].rstrip()


def test_registro_acpotefe_dadger_potencia_nas_colunas_do_manual():
    # A potência é F10.0 no manual, nas colunas 25-34. Escrita nas
    # colunas 25-35, "611.111" era lido pelo DECOMP como 611.11.
    linha = (
        "AC  288  POTEFE        1   611.111"
        + "                                   ABR  1 2026"
    )
    r = _verifica_reescrita(ACPOTEFE, linha)
    assert r.potencia == 611.111


def test_registro_acproesp_dadger_produtibilidade_com_seis_decimais():
    linha = _substitui_campo("AC  288  PROESP", 19, 10, "0.008829")
    r = _le_registro(ACPROESP, linha)
    assert r.data[1] == 0.008829
    assert _escreve_registro(r)[19:29] == "  0.008829"


def test_registro_ct_dadger_limites_com_tres_decimais():
    # Os limites são F5.0 no manual e admitem decimais no deck.
    linha = _substitui_campo(MockCT, 29, 5, "3.571")
    linha = _substitui_campo(linha, 34, 5, "0.744")
    r = _le_registro(CT, linha)
    assert r.data[4:6] == [3.571, 0.744]
    assert _escreve_registro(r)[29:39] == "3.5710.744"


def test_registro_uh_dadger_defluencia_minima_nas_colunas_do_manual():
    # A vazão defluente mínima é F10.0 no manual, nas colunas 25-34.
    linha = _substitui_campo(MockUH.rstrip("\n"), 24, 10, "1234.567")
    r = _verifica_reescrita(UH, linha)
    assert r.data[3] == 1234.567


def test_registros_restricoes_eletricas_dadger_codigo_com_quatro_digitos():
    # O código da restrição é I4 no manual, nas colunas 5-8. Os decks
    # preenchem só as colunas 5-7 quando o código tem até três dígitos.
    for classe, mock in [
        (RE, MockRE),
        (LU, MockLU),
        (FU, MockFU),
        (FT, MockFT),
        (FI, MockFI),
        (FE, MockFE),
    ]:
        linha = _substitui_campo(mock, 4, 4, "1001")
        r = _le_registro(classe, linha)
        assert r.data[0] == 1001, classe
        assert _escreve_registro(r)[:9] == linha[:9], classe
        r = _le_registro(classe, mock)
        assert _escreve_registro(r)[:9] == mock[:9], classe


def test_registro_pv_dadger_nas_colunas_do_manual():
    # A penalidade e a tolerância são F20.0 no manual, nas colunas 5-24
    # e 28-47.
    linha = "PV  " + "100000.00000".rjust(20) + "   " + "0.00000001".rjust(20)
    r = _verifica_reescrita(PV, linha)
    assert r.data[:2] == [100000.0, 1e-8]


def test_registro_ea_dadger_nas_colunas_do_manual():
    # As ENAs são 11F10.0 no manual, nas colunas 10-119.
    r = _verifica_reescrita(EA, MockEA)
    assert r.ena[0] == 1917.35


def test_registro_fp_dadger_tolerancia_nas_colunas_do_manual():
    # A tolerância para desvio é F3.0 no manual, nas colunas 67-69.
    linha = _substitui_campo(MockFP[:66], 66, 3, "2.5")
    r = _le_registro(FP, linha)
    assert r.data[12] == 2.5
    escrita = _escreve_registro(r)
    assert escrita[66:69] == "2.5"
    assert _le_registro(FP, escrita).data == r.data


def test_registro_he_dadger_arquivo_e_tolerancia_nas_colunas_do_manual():
    # O arquivo é A60 no manual, nas colunas 46-105, e o flag de
    # tolerância é I1, na coluna 107.
    arquivo = "produtibilidades_rhe_semanais.dat"
    linha = MockHE[:45] + arquivo.ljust(60) + " 1"
    r = _le_registro(HE, linha)
    assert r.arquivo_produtibilidades == arquivo
    assert r.tolerancia_simulacao_final == 1
    escrita = _escreve_registro(r)
    assert escrita[45:107] == linha[45:107]
    assert _le_registro(HE, escrita).data == r.data


def test_registro_rq_dadger_vazao_em_24_estagios():
    linha = "RQ   1   " + "  100" * 23 + "   0."
    r = _le_registro(RQ, linha)
    assert r.vazao == [100.0] * 23 + [0.0]
    escrita = _escreve_registro(r)
    assert len(escrita.rstrip()) == 129
    assert _le_registro(RQ, escrita).vazao == r.vazao


def test_registro_ci_dadger_cinco_patamares():
    # Com 5 patamares, o fator de perdas fica nas colunas 130-134.
    linha = (
        "CI    1  2 IMPORTA       1   " + "100.5200.0     15.50" * 5 + "3.000"
    )
    _verifica_reescrita(CI, linha)


def test_registro_ce_dadger_cinco_patamares():
    linha = (
        "CE    1  1 EXPORTA       1   " + "80.00150.0     42.75" * 5 + "5.000"
    )
    _verifica_reescrita(CE, linha)


def test_registro_pq_dadger_cinco_patamares():
    # Com 5 patamares, o fator de perdas fica nas colunas 50-54.
    _verifica_reescrita(PQ, MockPQ + " 2400 23003.000")


def test_registro_vl_dadger_coeficiente_com_expoente_negativo():
    linha = _substitui_campo(MockVL, 26, 15, "-1.23456789E-3")
    r = _le_registro(VL, linha)
    assert r.data[2] == -1.23456789e-3
    assert _escreve_registro(r)[26:41] == " -1.23456789E-3"


def test_registro_lu_dadger_limite_em_notacao_exponencial():
    # O manual usa 1.e+21 como limite "sem limite".
    linha = _substitui_campo(MockLU, 24, 10, "1.e+21")
    r = _le_registro(LU, linha)
    assert r.data[3] == 1e21
    escrita = _escreve_registro(r)
    assert escrita[24:34] == "    1.E+21"
    assert _le_registro(LU, escrita).data == r.data


def test_registro_ft_dadger_coeficiente_pequeno():
    linha = _substitui_campo(MockFT, 24, 10, "4.E-8")
    r = _le_registro(FT, linha)
    assert r.data[4] == 4e-8
    assert _le_registro(FT, _escreve_registro(r)).data[4] == 4e-8


def test_registros_dadger_campos_lidos_como_no_fortran():
    # O DECOMP ignora os brancos dos campos e aceita o expoente sem letra.
    linha = _substitui_campo(MockUH, 4, 3, "1 2")
    assert _le_registro(UH, linha).codigo_usina == 12
    linha = _substitui_campo(MockLU, 14, 10, "1.0+21")
    assert _le_registro(LU, linha).data[2] == 1e21


def test_registro_ci_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCI))
    r = CI()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert (
        r.data
        == [
            1,
            2,
            "IMPORTA",
            1,
            100.5,
            200.0,
            15.5,
            100.5,
            200.0,
            15.5,
            100.5,
            200.0,
            15.5,
            3.0,
        ]
        + [None] * 6
    )
    # O limite inferior fracionário (100.5) é preservado na escrita: o campo
    # F5.0 do manual admite decimais quando informados no deck.
    m2: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m2):
        with open("", "w") as fp:
            r.write(fp)
        escritas = "".join(c.args[0] for c in m2().write.call_args_list)
    assert escritas.rstrip() == MockCI
    assert r.numero_contrato == 1
    r.numero_contrato = 0
    assert r.numero_contrato == 0
    assert r.codigo_submercado == 2
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.nome_contrato == "IMPORTA"
    r.nome_contrato = "A"
    assert r.nome_contrato == "A"
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.limite_inferior == [100.5, 100.5, 100.5]
    r.limite_inferior = [1.0, 2.0, 3.0]
    assert r.limite_inferior == [1.0, 2.0, 3.0]
    assert r.fator_perdas == 3.0
    assert r.limite_superior == [200.0, 200.0, 200.0]
    r.limite_superior = [4.0, 5.0, 6.0]
    assert r.limite_superior == [4.0, 5.0, 6.0]
    assert r.custo == [15.5, 15.5, 15.5]
    r.custo = [7.0, 8.0, 9.0]
    assert r.custo == [7.0, 8.0, 9.0]
    assert r.fator_perdas == 3.0
    r.fator_perdas = 10.0
    assert r.fator_perdas == 10.0


def test_registro_ce_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCE))
    r = CE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert (
        r.data
        == [
            1,
            1,
            "EXPORTA",
            1,
            80.0,
            150.0,
            42.75,
            80.0,
            150.0,
            42.75,
            80.0,
            150.0,
            42.75,
            5.0,
        ]
        + [None] * 6
    )
    m2: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m2):
        with open("", "w") as fp:
            r.write(fp)
        escritas = "".join(c.args[0] for c in m2().write.call_args_list)
    assert escritas.rstrip() == MockCE
    assert r.numero_contrato == 1
    r.numero_contrato = 0
    assert r.numero_contrato == 0
    assert r.codigo_submercado == 1
    r.codigo_submercado = 0
    assert r.codigo_submercado == 0
    assert r.nome_contrato == "EXPORTA"
    r.nome_contrato = "A"
    assert r.nome_contrato == "A"
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.limite_inferior == [80.0, 80.0, 80.0]
    r.limite_inferior = [1.0, 2.0, 3.0]
    assert r.limite_inferior == [1.0, 2.0, 3.0]
    assert r.fator_perdas == 5.0
    assert r.limite_superior == [150.0, 150.0, 150.0]
    r.limite_superior = [4.0, 5.0, 6.0]
    assert r.limite_superior == [4.0, 5.0, 6.0]
    assert r.custo == [42.75, 42.75, 42.75]
    r.custo = [7.0, 8.0, 9.0]
    assert r.custo == [7.0, 8.0, 9.0]
    assert r.fator_perdas == 5.0
    r.fator_perdas = 10.0
    assert r.fator_perdas == 10.0


def test_registro_fc_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFC))
    r = FC()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == ["NEWV21", "../../cortesh.dat"]
    assert r.caminho == "../../cortesh.dat"
    r.caminho = "."
    assert r.caminho == "."


def test_registro_ea_dadger():
    m: MagicMock = mock_open(read_data="".join(MockEA))
    r = EA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [
        1,
        1917.35,
        1405.37,
        1633.83,
        1622.15,
        2694.79,
        2352.88,
        2843.12,
        5599.16,
        6315.02,
        10150.71,
        3773.21,
    ]
    assert r.codigo_ree == 1
    r.codigo_ree = 2
    assert r.codigo_ree == 2
    assert r.ena == [
        1917.35,
        1405.37,
        1633.83,
        1622.15,
        2694.79,
        2352.88,
        2843.12,
        5599.16,
        6315.02,
        10150.71,
        3773.21,
    ]
    r.ena = [1, 2, 3]
    assert r.ena == [1, 2, 3]


def test_registro_es_dadger():
    m: MagicMock = mock_open(read_data="".join(MockES))
    r = ES()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [
        1,
        5,
        1917.35,
        1405.37,
        1633.83,
        1622.15,
        2694.79,
    ]
    assert r.codigo_ree == 1
    r.codigo_ree = 2
    assert r.codigo_ree == 2
    assert r.numero_semanas_mes_anterior == 5
    r.numero_semanas_mes_anterior = 4
    assert r.numero_semanas_mes_anterior == 4
    assert r.ena == [
        1917.35,
        1405.37,
        1633.83,
        1622.15,
        2694.79,
    ]
    r.ena = [1, 2, 3]
    assert r.ena == [1, 2, 3]


def test_registro_qi_dadger():
    m: MagicMock = mock_open(read_data="".join(MockQI))
    r = QI()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [156, 136, 168, 174, 152, 128]
    assert r.codigo_usina == 156
    r.codigo_usina = 2
    assert r.codigo_usina == 2
    assert r.vazao == [136, 168, 174, 152, 128]
    r.vazao = [1, 2, 3]
    assert r.vazao == [1, 2, 3]


def test_registro_ti_dadger():
    m: MagicMock = mock_open(read_data="".join(MockTI))
    r = TI()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [
        107,
        -24.6,
        -24.6,
        -24.6,
        -24.6,
        -24.6,
        -24.6,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_usina == 107
    r.codigo_usina = 0
    assert r.codigo_usina == 0
    assert r.taxa == [-24.6, -24.6, -24.6, -24.6, -24.6, -24.6]
    r.taxa = [5.0]
    assert r.taxa == [5.0]


def test_registro_rq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockRQ))
    r = RQ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1, 100, 100, 100, 100, 100, 0] + [None] * 18
    assert r.codigo_ree == 1
    r.codigo_ree = 0
    assert r.codigo_ree == 0
    assert r.vazao == [100, 100, 100, 100, 100, 0]
    r.vazao = [100, 100, 100]
    assert r.vazao == [100, 100, 100]


def test_registro_ez_dadger():
    m: MagicMock = mock_open(read_data="".join(MockEZ))
    r = EZ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [251, 55.0]
    assert r.codigo_usina == 251
    r.codigo_usina = 200
    assert r.codigo_usina == 200
    assert r.volume == 55.0
    r.volume = 100.0
    assert r.volume == 100.0


def test_leitura_escrita_ez_dadger():
    # O campo é F5.0 no manual: valores escritos sem decimais ("55.")
    # também devem ser lidos e preservados na escrita.
    for linha, dados in [
        ("EZ  251   55.0", [251, 55.0]),
        ("EZ  252  100.0", [252, 100.0]),
        ("EZ  156  100.0", [156, 100.0]),
        ("EZ  251   55.", [251, 55.0]),
    ]:
        m: MagicMock = mock_open(read_data=linha)
        r = EZ()
        with patch("builtins.open", m):
            with open("", "") as fp:
                r.read(fp)
        assert r.data == dados
        m2: MagicMock = mock_open(read_data="")
        with patch("builtins.open", m2):
            with open("", "w") as fp:
                r.write(fp)
            escrita = "".join(c.args[0] for c in m2().write.call_args_list)
        m3: MagicMock = mock_open(read_data=escrita)
        r2 = EZ()
        with patch("builtins.open", m3):
            with open("", "") as fp:
                r2.read(fp)
        assert r2.data == dados


def test_registro_hv_dadger():
    m: MagicMock = mock_open(read_data="".join(MockHV))
    r = HV()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [3, 1, 6]
    assert r.codigo_restricao == 3
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio_inicial == 1
    r.estagio_inicial = 0
    assert r.estagio_inicial == 0
    assert r.estagio_final == 6
    r.estagio_final = 0
    assert r.estagio_final == 0


def test_registro_lv_dadger():
    m: MagicMock = mock_open(read_data="".join(MockLV))
    r = LV()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [101, 1, 3898.2, 38982.0]
    assert r.codigo_restricao == 101
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.limite_inferior == 3898.2
    r.limite_inferior = 0
    assert r.limite_inferior == 0
    assert r.limite_superior == 38982.0
    r.limite_superior = 0
    assert r.limite_superior == 0


def test_registro_cv_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCV))
    r = CV()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [117, 1, 43, -1.5866762, "VARM"]
    assert r.codigo_restricao == 117
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.codigo_usina == 43
    r.codigo_usina = 10
    assert r.codigo_usina == 10
    assert r.coeficiente == -1.5866762
    r.coeficiente = 1
    assert r.coeficiente == 1
    assert r.tipo == "VARM"
    r.tipo = ""
    assert r.tipo == ""


def test_registro_hq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockHQ))
    r = HQ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [5, 1, 6]
    assert r.codigo_restricao == 5
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio_inicial == 1
    r.estagio_inicial = 0
    assert r.estagio_inicial == 0
    assert r.estagio_final == 6
    r.estagio_final = 0
    assert r.estagio_final == 0


def test_registro_lq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockLQ))
    r = LQ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [
        10,
        1,
        300,
        9999,
        300,
        9999,
        300,
        9999,
        None,
        None,
        None,
        None,
    ]
    assert r.codigo_restricao == 10
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.limite_inferior == [300, 300, 300, None, None]
    r.limite_inferior = [0]
    assert r.limite_inferior == [0, None, None, None, None]
    assert r.limite_superior == [9999, 9999, 9999, None, None]
    r.limite_superior = [0, 0, 0, 0]
    assert r.limite_superior == [0, 0, 0, 0, None]


def test_registro_cq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCQ))
    r = CQ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [11, 1, 27, 1, "QDEF"]
    assert r.codigo_restricao == 11
    r.codigo_restricao = 5
    assert r.codigo_restricao == 5
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.codigo_usina == 27
    r.codigo_usina = 10
    assert r.codigo_usina == 10
    assert r.coeficiente == 1
    r.coeficiente = -1
    assert r.coeficiente == -1
    assert r.tipo == "QDEF"
    r.tipo = ""
    assert r.tipo == ""


def test_registro_ha_dadger():
    m: MagicMock = mock_open(read_data="".join(MockHA))
    r = HA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [7, 1, 6]
    assert r.codigo_restricao == 7
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio_inicial == 1
    r.estagio_inicial = 0
    assert r.estagio_inicial == 0
    assert r.estagio_final == 6
    r.estagio_final = 0
    assert r.estagio_final == 0


def test_registro_la_dadger():
    m: MagicMock = mock_open(read_data="".join(MockLA))
    r = LA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [7, 1, 150.5, 3200.0]
    assert r.codigo_restricao == 7
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.limite_inferior == 150.5
    r.limite_inferior = 0
    assert r.limite_inferior == 0
    assert r.limite_superior == 3200.0
    r.limite_superior = 0
    assert r.limite_superior == 0


def test_registro_ca_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCA))
    r = CA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [7, 1, 156]
    assert r.codigo_restricao == 7
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.codigo_usina == 156
    r.codigo_usina = 10
    assert r.codigo_usina == 10


def test_registro_ar_dadger():
    m: MagicMock = mock_open(read_data="".join(MockAR))
    r = AR()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1, None, None]
    assert r.estagio == 1
    r.estagio = 2
    assert r.estagio == 2
    assert r.alfa is None
    r.alfa = 50
    assert r.alfa == 50
    assert r.lamb is None
    r.lamb = 10
    assert r.lamb == 10


def test_registro_ev_dadger():
    m: MagicMock = mock_open(read_data="".join(MockEV))
    r = EV()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1, "INI"]
    assert r.modelo == 1
    r.modelo = 0
    assert r.modelo == 0
    assert r.volume_referencia == "INI"
    r.volume_referencia = "FIN"
    assert r.volume_referencia == "FIN"


def test_registro_he_dadger():
    m: MagicMock = mock_open(read_data="".join(MockHE))
    r = HE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1, 2, 60.0, 1, 1710.0, 1, 0, 0, "prodrhe.dat", None]
    assert r.codigo_restricao == 1
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.tipo_limite == 2
    r.tipo_limite = 0
    assert r.tipo_limite == 0
    assert r.limite == 60.0
    r.limite = 0
    assert r.limite == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.valor_penalidade == 1710
    r.valor_penalidade = 0
    assert r.valor_penalidade == 0
    assert r.forma_calculo_produtibilidades == 1
    r.forma_calculo_produtibilidades = 0
    assert r.forma_calculo_produtibilidades == 0
    assert r.tipo_valores_produtibilidades == 0
    r.tipo_valores_produtibilidades = 0
    assert r.tipo_valores_produtibilidades == 0
    assert r.tipo_penalidade == 0
    r.tipo_penalidade = 1
    assert r.tipo_penalidade == 1
    assert r.arquivo_produtibilidades == "prodrhe.dat"
    r.arquivo_produtibilidades = "teste.dat"
    assert r.arquivo_produtibilidades == "teste.dat"
    assert r.tolerancia_simulacao_final is None
    r.tolerancia_simulacao_final = 1
    assert r.tolerancia_simulacao_final == 1


def test_registro_cm_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCM))
    r = CM()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1, 1, 1.0]
    assert r.codigo_restricao == 1
    r.codigo_restricao = 0
    assert r.codigo_restricao == 0
    assert r.codigo_ree == 1
    r.codigo_ree = 0
    assert r.codigo_ree == 0
    assert r.coeficiente == 1.0
    r.coeficiente = 0
    assert r.coeficiente == 0


def test_registro_fj_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFJ))
    r = FJ()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == ["polinjus.dat"]
    assert r.arquivo == "polinjus.dat"
    r.arquivo = "teste.dat"
    assert r.arquivo == "teste.dat"


def test_registro_pd_dadger():
    m: MagicMock = mock_open(read_data="".join(MockPD))
    r = PD()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == ["PRIMAL"]
    assert r.algoritmo == "PRIMAL"
    r.algoritmo = "DUAL"
    assert r.algoritmo == "DUAL"


def test_registro_pu_dadger():
    m: MagicMock = mock_open(read_data="".join(MockPU))
    r = PU()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1]
    assert r.pl == 1
    r.pl = 0
    assert r.pl == 0


def test_registro_rc_dadger():
    m: MagicMock = mock_open(read_data="".join(MockRC))
    r = RC()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == ["ESCADA"]
    assert r.mnemonico == "ESCADA"
    r.mnemonico = ""
    assert r.mnemonico == ""


def test_registro_pe_dadger():
    m: MagicMock = mock_open(read_data="".join(MockPE))
    r = PE()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1, 0, 10000.00]
    assert r.codigo_submercado == 1
    r.codigo_submercado = 2
    assert r.codigo_submercado == 2
    assert r.tipo == 0
    r.tipo = 1
    assert r.tipo == 1
    assert r.penalidade == 10000.00
    r.penalidade = 500.00
    assert r.penalidade == 500.00


def test_registro_ts_dadger():
    m: MagicMock = mock_open(read_data="".join(MockTS))
    r = TS()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [0.00000000001, 0.000000000001, 1, 0.000000000005]
    assert r.tolerancia_primaria == 0.00000000001
    r.tolerancia_primaria = 0.00000000002
    assert r.tolerancia_primaria == 0.00000000002
    assert r.tolerancia_secundaria == 0.000000000001
    r.tolerancia_secundaria = 0.00000000002
    assert r.tolerancia_secundaria == 0.00000000002
    assert r.zera_coeficientes == 1
    r.zera_coeficientes = 0
    assert r.zera_coeficientes == 0
    assert r.tolerancia_teste_otimalidade == 0.000000000005
    r.tolerancia_teste_otimalidade = 0.00000000002
    assert r.tolerancia_teste_otimalidade == 0.00000000002


def test_registro_ts_dadger_decimais_implicitos():
    # As tolerâncias são F17.15 no manual: sem ponto decimal, "1" vale
    # 1e-15 para o DECOMP.
    linha = (
        "TS  "
        + "1".rjust(17)
        + " "
        + "1.E-7".rjust(17)
        + "   1   "
        + "5".rjust(17)
    )
    r = _le_registro(TS, linha)
    assert r.data == [1e-15, 1e-7, 1, 5e-15]


def test_leitura_escrita_ts_dadger():
    # Escrever o registro não pode sobrescrever a tolerância secundária
    # nem descartar a tolerância do teste de otimalidade (colunas 47-63).
    r = _le_registro(TS, MockTS)
    escrita = _escreve_registro(r)
    assert escrita.rstrip("\n") == MockTS
    assert _le_registro(TS, escrita).data == r.data


def test_registro_pv_dadger():
    m: MagicMock = mock_open(read_data="".join(MockPV))
    r = PV()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [
        10000000000000000.00,
        10000000000000000.00,
        1,
        1.2,
        10000000000000000.00,
        10000000000000000.00,
    ]
    assert r.penalidade_variaveis_folga == 10000000000000000.00
    r.penalidade_variaveis_folga = 12000000000000000.00
    assert r.penalidade_variaveis_folga == 12000000000000000.00
    assert r.tolerancia_viabilidade_restricoes == 10000000000000000.00
    r.tolerancia_viabilidade_restricoes = 12000000000000000.00
    assert r.tolerancia_viabilidade_restricoes == 12000000000000000.00
    assert r.iteracoes_atualizacao_penalidade == 1
    r.iteracoes_atualizacao_penalidade = 0
    assert r.iteracoes_atualizacao_penalidade == 0
    assert r.fator_multiplicacao_folga == 1.2
    r.fator_multiplicacao_folga = 1.5
    assert r.fator_multiplicacao_folga == 1.5
    assert r.valor_inicial_variaveis_folga == 10000000000000000.00
    r.valor_inicial_variaveis_folga = 12000000000000000.00
    assert r.valor_inicial_variaveis_folga == 12000000000000000.00
    assert r.valor_final_variaveis_folga == 10000000000000000.00
    r.valor_final_variaveis_folga = 12000000000000000.00
    assert r.valor_final_variaveis_folga == 12000000000000000.00


def test_registro_cx_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCX))
    r = CX()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [101, 102]
    assert r.codigo_newave == 101
    r.codigo_newave = 105
    assert r.codigo_newave == 105
    assert r.codigo_decomp == 102
    r.codigo_decomp = 110
    assert r.codigo_decomp == 110


def test_registro_fa_dadger():
    m: MagicMock = mock_open(read_data="".join(MockFA))
    r = FA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == ["indices.csv"]
    assert r.arquivo == "indices.csv"
    r.arquivo = "indices2.csv"
    assert r.arquivo == "indices2.csv"


def test_registro_vt_dadger():
    m: MagicMock = mock_open(read_data="".join(MockVT))
    r = VT()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == ["ventos.dat"]
    assert r.arquivo == "ventos.dat"
    r.arquivo = "ventos2.dat"
    assert r.arquivo == "ventos2.dat"


def test_registro_cs_dadger():
    m: MagicMock = mock_open(read_data="".join(MockCS))
    r = CS()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)
    assert r.data == [1]
    assert r.consistencia == 1
    r.consistencia = 0
    assert r.consistencia == 0


def test_registro_vl_dadger():
    m: MagicMock = mock_open(read_data="".join(MockVL))
    r = VL()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [288, 1, None, None, None, None, None]
    assert r.codigo_usina_influenciada == 288
    r.codigo_usina_influenciada = 0
    assert r.codigo_usina_influenciada == 0
    assert r.fator_impacto_defluencia == 1
    r.fator_impacto_defluencia = 0
    assert r.fator_impacto_defluencia == 0
    assert r.coeficiente_a0 is None
    r.coeficiente_a0 = 0
    assert r.coeficiente_a0 == 0
    assert r.coeficiente_a1 is None
    r.coeficiente_a1 = 0
    assert r.coeficiente_a1 == 0
    assert r.coeficiente_a2 is None
    r.coeficiente_a2 = 0
    assert r.coeficiente_a2 == 0
    assert r.coeficiente_a3 is None
    r.coeficiente_a3 = 0
    assert r.coeficiente_a3 == 0
    assert r.coeficiente_a4 is None
    r.coeficiente_a4 = 0
    assert r.coeficiente_a4 == 0


def test_registro_vu_dadger():
    m: MagicMock = mock_open(read_data="".join(MockVU))
    r = VU()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [288, 314, 1]
    assert r.codigo_usina_influenciada == 288
    r.codigo_usina_influenciada = 0
    assert r.codigo_usina_influenciada == 0
    assert r.codigo_usina_influenciadora == 314
    r.codigo_usina_influenciadora = 0
    assert r.codigo_usina_influenciadora == 0
    assert r.fator_impacto_defluencia == 1
    r.fator_impacto_defluencia = 0
    assert r.fator_impacto_defluencia == 0


def test_registro_va_dadger():
    m: MagicMock = mock_open(read_data="".join(MockVA))
    r = VA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [288, 288, 0.07]
    assert r.codigo_usina_influenciada == 288
    r.codigo_usina_influenciada = 0
    assert r.codigo_usina_influenciada == 0
    assert r.codigo_posto_influenciador == 288
    r.codigo_posto_influenciador = 0
    assert r.codigo_posto_influenciador == 0
    assert r.fator_impacto_incremental == 0.07
    r.fator_impacto_incremental = 0
    assert r.fator_impacto_incremental == 0


def test_registro_da_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDA))
    r = DA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [97, 98, 1, 17, 100, 20000]
    assert r.codigo_usina_retirada == 97
    r.codigo_usina_retirada = 0
    assert r.codigo_usina_retirada == 0
    assert r.codigo_usina_retorno == 98
    r.codigo_usina_retorno = 0
    assert r.codigo_usina_retorno == 0
    assert r.estagio == 1
    r.estagio = 0
    assert r.estagio == 0
    assert r.vazao_desviada == 17
    r.vazao_desviada = 0
    assert r.vazao_desviada == 0
    assert r.retorno_percentual == 100
    r.retorno_percentual = 0
    assert r.retorno_percentual == 0
    assert r.custo == 20000
    r.custo = 0
    assert r.custo == 0


def test_campos_nao_encontrados_dadger():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        d = Dadger.read(".")
    assert d.te is None
    assert d.sb(0) is None
    assert d.uh(0) is None
    assert d.ct(0, 0) is None
    assert d.dp(0, 0) is None
    assert d.ac(0, ACNUMCON, mes="", revisao=0, ano=0) is None
    assert d.cd(0, 0) is None
    assert d.tx is None
    assert d.gp is None
    assert d.ni is None
    assert d.dt is None
    assert d.re(0) is None
    assert d.lu(0, 0) is None
    assert d.vi(0) is None
    assert d.ir("") is None
    assert d.rt("") is None
    assert d.fc("") is None
    assert d.ti(0) is None
    assert d.fp(0, 0) is None
    assert d.ve(0) is None
    assert d.hv(0) is None
    assert d.lv(0, 0) is None
    assert d.hq(0) is None
    assert d.lq(0, 0) is None
    assert d.ha(0) is None
    assert d.la(0, 0) is None
    assert d.ca(0, 0) is None
    assert d.fe(0, 0) is None
    assert d.he(0, 0) is None
    assert d.cm(0) is None
    assert d.vl() is None
    assert d.va() is None
    assert d.vu() is None
    assert d.da() is None
    assert d.ia() is None
    assert d.ri() is None
    assert d.ci() is None
    assert d.ce() is None
    assert d.cx() is None
    assert d.pd() is None
    assert d.pu is None
    assert d.rc is None
    assert d.pe() is None
    assert d.ts() is None
    assert d.pv() is None
    assert d.cs is None
    assert d.vm(0) is None
    assert d.df_(0) is None


def test_campos_encontrados_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")
    assert d.te is not None
    assert d.sb(1) is not None
    assert d.uh(1) is not None
    assert d.ue(1) is not None
    assert d.ct(65, 1) is not None
    assert d.dp(1, 1) is not None
    assert d.ac(285, ACJUSMED) is not None
    assert d.cd(1, 1) is not None
    assert d.tx is not None
    assert d.gp is not None
    assert d.ni is not None
    assert d.dt is not None
    assert d.re(449) is not None
    assert d.lu(449, 1) is not None
    assert d.vi(156) is not None
    assert d.ir("GRAFICO") is not None
    assert d.rt("CRISTA") is not None
    assert d.fc("NEWV21") is not None
    assert d.ti(1) is not None
    assert d.mp(119) is not None
    assert d.mt(149, 2) is not None
    assert d.fd(66, 50) is not None
    assert d.fp(999, 1) is not None
    assert d.ve(1) is not None
    assert d.hv(101) is not None
    assert d.lv(101, 1) is not None
    assert d.hq(254) is not None
    assert d.lq(254, 1) is not None
    assert d.ha(7) is not None
    assert d.la(7, 1) is not None
    assert d.ca(7, 1) is not None
    assert d.fe(449, 1, 1, 2) is not None
    assert d.he(1, 1) is not None
    assert d.cm(1) is not None
    assert len(d.lq(df=True).columns) == 12
    assert d.ia(1) is not None
    assert d.ri(66) is not None
    assert len(d.ue(df=True)) == 4
    assert "taxa_consumo" in d.ue(df=True).columns
    assert "limite_de_para_1" in d.ia(df=True).columns
    assert "limite_para_de_5" in d.ia(df=True).columns
    assert d.ez(251) is not None
    assert d.ci(1, 2, 1) is not None
    assert d.ce(1, 1, 1) is not None
    assert d.pd("PRIMAL") is not None
    assert d.pu is not None
    assert d.rc is not None
    assert d.pe(1) is not None
    assert d.ts() is not None
    assert d.pv() is not None
    assert d.cs is not None


def test_ci_ce_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")

    # Um mesmo contrato aparece em múltiplos estágios
    assert len(d.ci(numero_contrato=1)) == 2
    assert len(d.ce(numero_contrato=1)) == 2

    ci = d.ci(numero_contrato=2, estagio=1)
    assert isinstance(ci, CI)
    assert ci.codigo_submercado == 2
    assert ci.nome_contrato == "IMPORTB"
    assert ci.limite_inferior == [50.0, 50.0, 50.0]
    assert ci.limite_superior == [90.0, 90.0, 90.0]
    assert ci.custo == [12.0, 12.0, 12.0]
    assert ci.fator_perdas == 2.0

    ce = d.ce(numero_contrato=1, estagio=2)
    assert isinstance(ce, CE)
    assert ce.limite_inferior == [85.0, 85.0, 85.0]
    assert ce.custo == [43.75, 43.75, 43.75]
    assert ce.fator_perdas == 5.0

    # DataFrame: uma linha por (contrato, estágio), colunas por patamar
    df_ci = d.ci(df=True)
    assert len(df_ci) == 3
    for coluna in [
        "numero_contrato",
        "codigo_submercado",
        "nome_contrato",
        "estagio",
        "fator_perdas",
        "limite_inferior_1",
        "limite_inferior_3",
        "limite_superior_1",
        "limite_superior_3",
        "custo_1",
        "custo_3",
    ]:
        assert coluna in df_ci.columns
    assert "limite_inferior_4" not in df_ci.columns

    df_ce = d.ce(df=True)
    assert len(df_ce) == 2
    assert "fator_perdas" in df_ce.columns
    assert "custo_3" in df_ce.columns


def test_acaltefe_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")

    altefe = d.ac(275, ACALTEFE)
    assert isinstance(altefe, ACALTEFE)
    assert altefe.indice_conjunto == 2
    assert altefe.altura == 45.3

    df_altefe = d.ac(None, ACALTEFE, df=True)
    assert df_altefe["codigo_usina"].tolist() == [275]
    assert df_altefe["indice_conjunto"].tolist() == [2]
    assert df_altefe["altura"].tolist() == [45.3]


def test_fe_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")

    assert len(d.fe(codigo_restricao=449)) == 3
    fe = d.fe(449, 1, 1, 1)
    assert isinstance(fe, FE)
    assert fe.coeficiente == -1.0

    df_fe = d.fe(df=True)
    assert df_fe["estagio"].tolist() == [1, 3, 1]
    assert df_fe["codigo_submercado"].tolist() == [2, 2, 1]
    assert df_fe["coeficiente"].tolist() == [1.0, 0.5, -1.0]


def test_ha_la_ca_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")

    ha = d.ha(7)
    assert isinstance(ha, HA)
    assert ha.estagio_final == 6
    la = d.la(7, 3)
    assert isinstance(la, LA)
    assert la.limite_inferior == 200.0
    ca = d.ca(7, 1)
    assert isinstance(ca, CA)
    assert ca.codigo_usina == 156

    df_la = d.la(df=True)
    assert df_la["estagio"].tolist() == [1, 3]
    assert df_la["limite_inferior"].tolist() == [150.5, 200.0]
    assert df_la["limite_superior"].tolist() == [3200.0, 3000.0]
    assert d.ha(df=True)["codigo_restricao"].tolist() == [7]
    assert d.ca(df=True)["codigo_usina"].tolist() == [156]


def _le_dadger(linhas: list[str]) -> Dadger:
    m: MagicMock = mock_open(read_data="".join(linhas))
    with patch("builtins.open", m):
        return Dadger.read("./tests/mocks/arquivos/dadger.py")


def _escreve_dadger(d: Dadger) -> str:
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        d.write("./tests/mocks/arquivos/dadger.py")
        chamadas = m.mock_calls
        return "".join(chamadas[i].args[0] for i in range(2, len(chamadas) - 1))


def test_vm_df_dadger():
    d = _le_dadger(MockDadgerEnchimento)

    vm = d.vm(301)
    assert isinstance(vm, VM)
    assert vm.taxa_enchimento == [80.0] * 6
    df = d.df_(codigo_usina=301)
    assert isinstance(df, DF)
    assert df.vazao_defluente_minima == [12.0] * 6
    assert d.df_(302).vazao_defluente_minima == [7.5] * 8
    assert [r.codigo_usina for r in d.vm()] == [301, 302]
    assert [r.codigo_usina for r in d.df_()] == [301, 302]
    assert d.vm(303) is None
    assert d.df_(303) is None
    textos = [r.data for r in d.data.of_type(DefaultRegister)]
    assert not [t for t in textos if t.startswith(("VM", "DF"))]


def test_vm_df_dadger_como_dataframe():
    # A UHE 302 tem mais estágios que a 301, a primeira do arquivo.
    d = _le_dadger(MockDadgerEnchimento)

    df_vm = d.vm(df=True)
    assert df_vm.columns.tolist() == ["codigo_usina"] + [
        f"taxa_enchimento_{i}" for i in range(1, 9)
    ]
    assert df_vm["codigo_usina"].tolist() == [301, 302]
    assert df_vm["taxa_enchimento_1"].tolist() == [80.0, 45.0]
    assert df_vm["taxa_enchimento_8"].isna().tolist() == [True, False]

    df_df = d.df_(df=True)
    assert df_df.columns.tolist() == ["codigo_usina"] + [
        f"vazao_defluente_minima_{i}" for i in range(1, 9)
    ]
    assert df_df["codigo_usina"].tolist() == [301, 302]
    assert df_df["vazao_defluente_minima_6"].tolist() == [12.0, 7.5]
    assert df_df["vazao_defluente_minima_7"].isna().tolist() == [True, False]


def test_leitura_escrita_vm_df_dadger():
    # Como nos demais registros, os valores são escritos com a precisão
    # do modelo e a linha tem brancos até a última coluna do manual (129).
    # O DECOMP lê os mesmos valores do arquivo original.
    d = _le_dadger(MockDadgerEnchimento)
    escrito = _escreve_dadger(d)

    linhas = escrito.split("\n")[:-1]
    assert linhas[:3] == [
        linha.rstrip("\n") for linha in MockDadgerEnchimento[:3]
    ]
    assert [linha.rstrip() for linha in linhas[3:]] == [
        "VM  301  " + "80.00" * 6,
        "DF  301  " + "12.00" * 6,
        "VM  302  " + "45.00" * 8,
        "DF  302  " + " 7.50" * 8,
    ]
    assert all(len(linha) == 129 for linha in linhas[3:])
    assert _le_dadger([escrito]) == d
    assert _compara_leitura_decomp("".join(MockDadgerEnchimento), escrito).empty


def test_cx_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")

    cx = d.cx(codigo_newave=132, codigo_decomp=146)
    assert isinstance(cx, CX)
    assert len(d.cx(codigo_newave=176)) == 3

    df_cx = d.cx(df=True)
    assert list(df_cx.columns) == ["codigo_decomp", "codigo_newave"]
    assert df_cx["codigo_newave"].tolist() == [132, 132, 176, 176, 176]
    assert df_cx["codigo_decomp"].tolist() == [147, 146, 175, 174, 173]


def test_ea_dadger():
    m: MagicMock = mock_open(read_data=MockEA + "\n")
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")

    ea = d.ea(1)
    assert isinstance(ea, EA)
    assert ea.codigo_ree == 1
    df_ea = d.ea(df=True)
    assert df_ea["codigo_ree"].tolist() == [1]
    assert "ena_1" in df_ea.columns


def test_registros_modelados_dadger():
    # Todo registro modelado precisa estar em REGISTERS para ser lido
    registros = [
        c
        for _, c in inspect.getmembers(modelos_dadger, inspect.isclass)
        if issubclass(c, Register) and c.__module__ == modelos_dadger.__name__
    ]
    assert [r for r in registros if r not in Dadger.REGISTERS] == []


def test_ez_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")

    ez = d.ez(codigo_usina=251)
    assert isinstance(ez, EZ)
    assert ez.volume == 55.0
    assert len(d.ez(volume=100.0)) == 9

    df_ez = d.ez(df=True)
    assert len(df_ez) == 10
    assert list(df_ez.columns) == ["codigo_usina", "volume"]
    assert df_ez["codigo_usina"].tolist() == [
        251,
        252,
        253,
        257,
        261,
        162,
        156,
        148,
        155,
        57,
    ]


def test_cria_lu_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")
        lu = d.lu(1, 2)
        assert lu is not None
        assert lu.limite_inferior == d.lu(1, 1).limite_inferior
        lu.limite_inferior = [0.0]
        assert lu.limite_inferior != d.lu(1, 1).limite_inferior
        assert lu.limite_superior == d.lu(1, 1).limite_superior
        lu.limite_superior = [0.0]
        assert lu.limite_superior != d.lu(1, 1).limite_superior


def test_cria_lv_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")
        lv = d.lv(3, 2)
        assert lv is not None
        assert lv.limite_inferior == d.lv(3, 1).limite_inferior
        lv.limite_inferior = 0.0
        assert lv.limite_inferior != d.lv(3, 1).limite_inferior
        assert lv.limite_superior == d.lv(3, 1).limite_superior
        lv.limite_superior = 0.0
        assert lv.limite_superior != d.lv(3, 1).limite_superior


def test_cria_la_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")
        la = d.la(7, 2)
        assert la is not None
        assert la.limite_inferior == d.la(7, 1).limite_inferior
        la.limite_inferior = 0.0
        assert la.limite_inferior != d.la(7, 1).limite_inferior
        assert la.limite_superior == d.la(7, 1).limite_superior
        la.limite_superior = 0.0
        assert la.limite_superior != d.la(7, 1).limite_superior
        assert d.la(7, 4).limite_inferior == d.la(7, 3).limite_inferior
        assert d.la(7, 7) is None


def test_cria_lq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")
        lq = d.lq(5, 2)
        assert lq is not None
        assert lq.limite_inferior == d.lq(5, 1).limite_inferior
        lq.limite_inferior = [0.0]
        assert lq.limite_inferior != d.lq(5, 1).limite_inferior
        assert lq.limite_superior == d.lq(5, 1).limite_superior
        lq.limite_superior = [0.0]
        assert lq.limite_superior != d.lq(5, 1).limite_superior


def test_eq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d1 = Dadger.read("./tests/mocks/arquivos/dadger.py")
        d2 = Dadger.read("./tests/mocks/arquivos/dadger.py")
        assert d1 == d2


def test_neq_dadger():
    m: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m):
        d1 = Dadger.read("./tests/mocks/arquivos/dadger.py")
        d2 = Dadger.read("./tests/mocks/arquivos/dadger.py")
        d2.te.titulo = "Teste"
        assert d1 != d2


def test_leitura_escrita_dadger():
    m_leitura: MagicMock = mock_open(read_data="".join(MockDadger))
    with patch("builtins.open", m_leitura):
        d1 = Dadger.read("./tests/mocks/arquivos/dadger.py")
    m_escrita: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m_escrita):
        d1.write("./tests/mocks/arquivos/dadger.py")
        # Recupera o que foi escrito
        chamadas = m_escrita.mock_calls
        linhas_escritas = [
            chamadas[i].args[0] for i in range(2, len(chamadas) - 1)
        ]
    m_releitura: MagicMock = mock_open(read_data="".join(linhas_escritas))
    with patch("builtins.open", m_releitura):
        d2 = Dadger.read("./tests/mocks/arquivos/dadger.py")
        assert d1 == d2


def _compara_leitura_decomp(original: str, modificado: str):
    arquivos = [
        mock_open(read_data=texto.encode("latin-1")).return_value
        for texto in [original, modificado]
    ]
    with patch("builtins.open", MagicMock(side_effect=arquivos)):
        return Dadger.compara_leitura_decomp("original", "modificado")


def test_compara_leitura_decomp_dadger_sem_diferencas():
    original = "& Usinas\r\n" + MockUH.rstrip("\n") + "\r\n"
    modificado = "& Hidrelétricas\n" + MockUH.rstrip("\n") + "   \n"
    df = _compara_leitura_decomp(original, modificado)
    assert df.empty
    assert df.columns.tolist() == [
        "linha",
        "registro",
        "coluna_inicial",
        "coluna_final",
        "texto_original",
        "texto_modificado",
        "valor_original",
        "valor_modificado",
    ]


def test_compara_leitura_decomp_dadger_com_diferenca():
    original = "& Potência\nAC  288  POTEFE        1   611.111\n"
    modificado = "& Potência\nAC  288  POTEFE        1   611.110\n"
    df = _compara_leitura_decomp(original, modificado)
    assert df.to_dict("records") == [
        {
            "linha": 2,
            "registro": "ACPOTEFE",
            "coluna_inicial": 25,
            "coluna_final": 34,
            "texto_original": "   611.111",
            "texto_modificado": "   611.110",
            "valor_original": 611.111,
            "valor_modificado": 611.11,
        }
    ]


def test_compara_leitura_decomp_dadger_com_numero_de_linhas_diferente():
    with pytest.raises(ValueError, match="números de linhas diferentes"):
        _compara_leitura_decomp(MockUH, MockUH + MockUH)


def test_compara_leitura_decomp_dadger_escrito_pela_idecomp():
    original = "".join(MockDadger)
    m_leitura: MagicMock = mock_open(read_data=original)
    with patch("builtins.open", m_leitura):
        d = Dadger.read("./tests/mocks/arquivos/dadger.py")
    m_escrita: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m_escrita):
        d.write("./tests/mocks/arquivos/dadger.py")
        chamadas = m_escrita.mock_calls
        escrito = "".join(
            chamadas[i].args[0] for i in range(2, len(chamadas) - 1)
        )
    df = _compara_leitura_decomp(original, escrito)
    assert df.empty, df.to_string()
