from io import BytesIO
from unittest.mock import MagicMock, patch

import pandas as pd  # type: ignore[import-untyped]
import pytest

from idecomp.decomp.hidr import Hidr
from idecomp.decomp.modelos.hidr import RegistroUHEHidr, RegistroUHEHidrF64
from tests.mocks.mock_open import mock_open

ARQ_TESTE = "./tests/mocks/arquivos/hidr.dat"
ARQ_TESTE_F64 = "./tests/mocks/arquivos/hidr_f64.dat"

# Os dois mocks são arquivos reais independentes, com quantidades de
# usinas diferentes: o mock f32 (hidr.dat) tem 600 registros e o mock
# f64 (hidr_f64.dat) tem 320.
NUM_REGISTROS_F32 = 600
NUM_REGISTROS_F64 = 320


def converte_arq_teste_para_f64() -> bytes:
    h = Hidr.read(ARQ_TESTE)
    h.converte_tamanho_registro("f64")
    buffer = BytesIO()
    h.write(buffer)
    return buffer.getvalue()


def test_registro_uhe_hidr():
    r = RegistroUHEHidr()
    with open(ARQ_TESTE, "rb") as fp:
        r.read(fp, storage="BINARY")

    assert len(r.data) == 111
    assert r.nome == "CAMARGOS"


def test_registro_uhe_hidr_f64():
    r = RegistroUHEHidrF64()
    with open(ARQ_TESTE_F64, "rb") as fp:
        r.read(fp, storage="BINARY")

    assert len(r.data) == 111
    assert r.nome == "CAMARGOS"
    assert r.posto == 1
    assert r.volume_minimo == pytest.approx(107.6, rel=1e-6)
    assert r.polinomio_volume_cota == pytest.approx(
        [893.0279, 0.06682515, -0.0001183834, 1.282643e-07, -5.560146e-11],
        rel=1e-12,
    )
    assert r.polinomio_cota_area == pytest.approx(
        [3211416.0, -10547.2, 11.54139, -0.004207735, 0.0],
        rel=1e-12,
        abs=1e-15,
    )
    assert r.canal_fuga_medio == pytest.approx(885.72906, rel=1e-6)
    assert r.data_referencia == "13-05-26"
    assert r.tipo_regulacao == "M"


def test_atributos_encontrados_hidr():
    h = Hidr.read(ARQ_TESTE)
    assert h.cadastro is not None


def test_atributos_encontrados_hidr_f64():
    h = Hidr.read(ARQ_TESTE_F64)
    assert h.cadastro is not None


def test_atributos_nao_encontrados_hidr():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        ad = Hidr.read(ARQ_TESTE)
        assert ad.cadastro is None


def test_atributos_nao_encontrados_hidr_f64():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        ad = Hidr.read(ARQ_TESTE_F64)
        assert ad.cadastro is None


def test_eq_hidr():
    h1 = Hidr.read(ARQ_TESTE)
    h2 = Hidr.read(ARQ_TESTE)
    assert h1 == h2


def test_eq_hidr_f64():
    h1 = Hidr.read(ARQ_TESTE_F64)
    h2 = Hidr.read(ARQ_TESTE_F64)
    assert h1 == h2


def test_neq_hidr():
    h1 = Hidr.read(ARQ_TESTE)
    h2 = Hidr.read(ARQ_TESTE)
    h2.cadastro.iloc[0, 0] = "TESTE"
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        h2.write(ARQ_TESTE)
        assert h1 != h2


def test_neq_hidr_f64():
    h1 = Hidr.read(ARQ_TESTE_F64)
    h2 = Hidr.read(ARQ_TESTE_F64)
    h2.cadastro.iloc[0, 0] = "TESTE"
    h2.write(BytesIO())
    assert h1 != h2


def test_deteccao_formato_792():
    # Mock f32 com 600 registros
    h = Hidr.read(ARQ_TESTE)
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F32


def test_deteccao_formato_832():
    # Mock f64 com 320 registros
    h = Hidr.read(ARQ_TESTE_F64)
    assert h.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F64


def test_deteccao_formato_f32_320():
    # Os dois tamanhos de registro podem conter 320 ou 600 usinas. O
    # mock f32 tem 600 registros; truncamos para 320 para validar a
    # detecção do tamanho f32 menor.
    with open(ARQ_TESTE, "rb") as fp:
        conteudo = fp.read(NUM_REGISTROS_F64 * RegistroUHEHidr.TAMANHO_REGISTRO)
    h = Hidr.read(conteudo)
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F64


def test_deteccao_formato_f64_600():
    # Converte o mock f32 (600 registros) para f64, obtendo um conteúdo
    # de 600 registros de 832 bytes, e valida a detecção desse formato.
    h32 = Hidr.read(ARQ_TESTE)
    h32.converte_tamanho_registro("f64")
    buffer = BytesIO()
    h32.write(buffer)
    h = Hidr.read(buffer.getvalue())
    assert h.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F32


def test_leitura_com_versao_explicita():
    h32 = Hidr.read(ARQ_TESTE, version="f32")
    assert h32.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    h64 = Hidr.read(ARQ_TESTE_F64, version="f64")
    assert h64.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO


def test_escrita_mantem_formato_f64():
    h64 = Hidr.read(ARQ_TESTE_F64)
    buffer = BytesIO()
    h64.write(buffer)
    assert (
        len(buffer.getvalue())
        == NUM_REGISTROS_F64 * RegistroUHEHidrF64.TAMANHO_REGISTRO
    )


def test_conversao_para_f64():
    conteudo = converte_arq_teste_para_f64()
    assert (
        len(conteudo) == NUM_REGISTROS_F32 * RegistroUHEHidrF64.TAMANHO_REGISTRO
    )
    h32 = Hidr.read(ARQ_TESTE)
    h64 = Hidr.read(conteudo)
    assert h64.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    pd.testing.assert_frame_equal(h32.cadastro, h64.cadastro)


def test_conversao_para_f32():
    h64 = Hidr.read(ARQ_TESTE_F64)
    h32 = Hidr.read(ARQ_TESTE_F64)
    h32.converte_tamanho_registro("f32")
    buffer = BytesIO()
    h32.write(buffer)
    assert (
        len(buffer.getvalue())
        == NUM_REGISTROS_F64 * RegistroUHEHidr.TAMANHO_REGISTRO
    )
    relido = Hidr.read(buffer.getvalue())
    assert relido.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    # A conversão para f32 perde precisão nos coeficientes dos
    # polinômios, então a comparação é aproximada
    pd.testing.assert_frame_equal(
        h64.cadastro, relido.cadastro, check_exact=False, rtol=1e-6
    )


def test_conversao_ida_e_volta_preserva_valores():
    h1 = Hidr.read(ARQ_TESTE)
    h2 = Hidr.read(ARQ_TESTE)
    h2.converte_tamanho_registro("f64")
    h2.converte_tamanho_registro("f32")
    assert h2.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    assert h1 == h2


def test_conversao_precisao_invalida():
    h = Hidr.read(ARQ_TESTE)
    with pytest.raises(ValueError, match="Precisão inválida: 'f16'"):
        h.converte_tamanho_registro("f16")


def test_deteccao_formato_desconhecido():
    # 82368 bytes não corresponde a 320 nem a 600 registros de 792 ou
    # 832 bytes, então o tamanho não é reconhecido: a leitura emite um
    # aviso e assume o formato f32 (792 bytes).
    with open(ARQ_TESTE, "rb") as fp:
        conteudo = fp.read(82368)
    with pytest.warns(UserWarning, match="não corresponde a nenhum formato"):
        h = Hidr.read(conteudo)
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO


def test_leitura_escrita_hidr():
    h1 = Hidr.read(ARQ_TESTE)
    m_escrita: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m_escrita):
        h1.write(ARQ_TESTE)
        # Recupera o que foi escrito
        chamadas = m_escrita.mock_calls
        linhas_escritas = [
            chamadas[i].args[0] for i in range(1, len(chamadas) - 1)
        ]
    m_releitura: MagicMock = mock_open(read_data=b"".join(linhas_escritas))
    with patch("builtins.open", m_releitura):
        h2 = Hidr.read(ARQ_TESTE)
        assert h1 == h2


def test_leitura_escrita_hidr_f64():
    h1 = Hidr.read(ARQ_TESTE_F64)
    buffer = BytesIO()
    h1.write(buffer)
    h2 = Hidr.read(buffer.getvalue())
    assert h2.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert h1 == h2


@pytest.mark.parametrize(
    "arq, converter_f64",
    [(ARQ_TESTE, False), (ARQ_TESTE_F64, False), (ARQ_TESTE, True)],
)
def test_edicao_maquinas_conjunto_roundtrip(arq: str, converter_f64: bool):
    h1 = Hidr.read(arq)
    if converter_f64:
        h1.converte_tamanho_registro("f64")
    idx = h1.cadastro[h1.cadastro["maquinas_conjunto_1"] > 0].index[0]
    esperados = [
        int(h1.cadastro.loc[idx, f"maquinas_conjunto_{i}"]) + i
        for i in range(1, 6)
    ]
    for i, val in enumerate(esperados, start=1):
        h1.cadastro.loc[idx, f"maquinas_conjunto_{i}"] = val
    buf = BytesIO()
    h1.write(buf)
    h2 = Hidr.read(buf.getvalue())
    obtidos = [
        int(h2.cadastro.loc[idx, f"maquinas_conjunto_{i}"]) for i in range(1, 6)
    ]
    assert obtidos == esperados


@pytest.mark.parametrize(
    "arq, op_start",
    [(ARQ_TESTE, 196), (ARQ_TESTE_F64, 236)],
)
def test_preservacao_bytes_opacos_e_latin1(arq: str, op_start: int):
    with open(arq, "rb") as fp:
        raw = bytearray(fp.read())
    payload = (bytes(range(128, 256)) * 3)[:300]
    raw[op_start : op_start + 300] = payload
    h = Hidr.read(bytes(raw))
    idx = h.cadastro.index[0]
    h.cadastro.loc[idx, "nome_usina"] = "SÃO SIMÃO"
    h.cadastro.loc[idx, "observacao"] = "Vazão ecológica 100%"
    buf = BytesIO()
    h.write(buf)
    out = buf.getvalue()
    assert len(out) == len(raw)
    assert out[op_start : op_start + 300] == payload
    assert out[:12] == "SÃO SIMÃO".ljust(12).encode("latin-1")
    h2 = Hidr.read(out)
    assert h2.cadastro.loc[idx, "nome_usina"] == "SÃO SIMÃO"
    assert h2.cadastro.loc[idx, "observacao"] == "Vazão ecológica 100%"


def test_escrita_hidr_caractere_fora_latin1_levanta_erro():
    h = Hidr.read(ARQ_TESTE)
    idx = h.cadastro.index[0]
    h.cadastro.loc[idx, "nome_usina"] = "USINA €"
    with pytest.raises(UnicodeEncodeError):
        h.write(BytesIO())


@pytest.mark.parametrize(
    "arq, op_start",
    [(ARQ_TESTE, 196), (ARQ_TESTE_F64, 236)],
)
def test_reordenacao_cadastro_preserva_usina_e_bytes_opacos(
    arq: str, op_start: int
):
    with open(arq, "rb") as fp:
        raw = bytearray(fp.read())
    h_tmp = Hidr.read(bytes(raw))
    rec_sz = h_tmp.tamanho_registro
    op1 = b"\xaa" * 300
    op2 = b"\xbb" * 300
    raw[op_start : op_start + 300] = op1
    raw[rec_sz + op_start : rec_sz + op_start + 300] = op2

    h = Hidr.read(bytes(raw))
    df = h.cadastro.copy()
    nome1 = df.at[1, "nome_usina"]
    nome2 = df.at[2, "nome_usina"]
    df.at[1, "maquinas_conjunto_1"] = 7
    df.at[2, "maquinas_conjunto_1"] = 9
    h.cadastro = df.loc[[2, 1, *df.index[2:]]]

    buf = BytesIO()
    h.write(buf)
    out = buf.getvalue()
    assert out[op_start : op_start + 300] == op1
    assert out[rec_sz + op_start : rec_sz + op_start + 300] == op2

    h2 = Hidr.read(out)
    assert h2.cadastro.at[1, "maquinas_conjunto_1"] == 7
    assert h2.cadastro.at[2, "maquinas_conjunto_1"] == 9
    assert h2.cadastro.at[1, "nome_usina"] == nome1
    assert h2.cadastro.at[2, "nome_usina"] == nome2


@pytest.mark.parametrize("arq", [ARQ_TESTE, ARQ_TESTE_F64])
@pytest.mark.parametrize(
    "caso",
    [
        "duplicado",
        "ausente",
        "excesso",
        "fora_faixa_zero",
        "fora_faixa_acima",
        "nulo",
        "tipo_bool",
        "tipo_float",
        "tipo_str",
        "coluna_ausente",
        "coluna_duplicada",
    ],
)
def test_validacao_atomica_cadastro_hidr(arq: str, caso: str):
    h = Hidr.read(arq)
    df = h.cadastro.copy()
    n = len(df)
    if caso == "duplicado":
        df.index = pd.Index([1, 1, *df.index[2:]], name="codigo_usina")
    elif caso == "ausente":
        df = df.iloc[:-1]
    elif caso == "excesso":
        extra = df.iloc[[0]].copy()
        extra.index = pd.Index([n + 1], name="codigo_usina")
        df = pd.concat([df, extra])
    elif caso == "fora_faixa_zero":
        df.index = pd.Index([0, *df.index[1:]], name="codigo_usina")
    elif caso == "fora_faixa_acima":
        df.index = pd.Index([n + 1, *df.index[1:]], name="codigo_usina")
    elif caso == "nulo":
        df.index = pd.Index([None, *df.index[1:]], name="codigo_usina")
    elif caso == "tipo_bool":
        df.index = pd.Index(
            [True, *df.index[1:]], dtype=object, name="codigo_usina"
        )
    elif caso == "tipo_float":
        df.index = pd.Index(
            [1.0, *df.index[1:]], dtype=object, name="codigo_usina"
        )
    elif caso == "tipo_str":
        df.index = pd.Index(
            ["1", *df.index[1:]], dtype=object, name="codigo_usina"
        )
    elif caso == "coluna_duplicada":
        df = pd.concat([df, df[["maquinas_conjunto_1"]]], axis=1)
    elif caso == "coluna_ausente":
        df = df.drop(columns=["maquinas_conjunto_1"])

    if caso != "coluna_ausente":
        df.iloc[0, df.columns.get_loc("nome_usina")] = "ALTERADO"
    h.cadastro = df

    snapshot = [list(r.data) for r in h.data.of_type(RegistroUHEHidr)]
    with pytest.raises(ValueError):
        h.write(BytesIO())
    depois = [list(r.data) for r in h.data.of_type(RegistroUHEHidr)]
    assert depois == snapshot
