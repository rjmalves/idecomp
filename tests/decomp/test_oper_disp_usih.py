from pathlib import Path
from unittest.mock import MagicMock, patch

import idecomp
from idecomp.decomp.dec_oper_usit import DecOperUsit
from idecomp.decomp.oper_disp_usih import OperDispUsih
from tests.mocks.arquivos.dec_oper_usit import MockDecOperUsit
from tests.mocks.arquivos.oper_disp_usih import MockOperDispUsih
from tests.mocks.mock_open import mock_open


def test_atributos_encontrados_oper_disp_usih():
    m: MagicMock = mock_open(read_data="".join(MockOperDispUsih))
    with patch("builtins.open", m):
        rel = OperDispUsih.read("./tests/mocks/arquivos/oper_disp_usih.py")
        assert rel.versao == "31.27"
        assert rel.tabela.at[0, "estagio"] == 1
        assert rel.tabela.at[0, "cenario"] == 1
        assert rel.tabela.at[0, "patamar"] == 1
        assert rel.tabela.at[0, "codigo_usina"] == 1
        assert rel.tabela.at[0, "nome_usina"] == "CAMARGOS"
        assert rel.tabela.at[0, "codigo_submercado"] == 1
        assert rel.tabela.at[0, "nome_submercado"] == "SE"
        assert rel.tabela.at[0, "volume_inicial_hm3"] == 782.05
        assert rel.tabela.at[0, "volume_final_hm3"] == 792.00
        assert rel.tabela.at[0, "vazao_vertida_m3s"] == 0.00
        assert rel.tabela.at[0, "vazao_turbinada_m3s"] == 81.62
        assert rel.tabela.at[0, "vazao_turbinada_maxima_m3s"] == 217.53
        assert rel.tabela.at[0, "geracao_hidraulica"] == 19.39
        assert rel.tabela.at[0, "geracao_hidraulica_maxima"] == 46.00
        assert rel.tabela.at[0, "geracao_hidraulica_maxima_pl"] == 45.93


def test_atributos_nao_encontrados_oper_disp_usih():
    m: MagicMock = mock_open(read_data="".join(""))
    with patch("builtins.open", m):
        d = OperDispUsih.read("./tests/mocks/arquivos/oper_disp_usih.py")
        assert d.tabela is None
        assert d.versao is None


def test_eq_oper_disp_usih():
    m: MagicMock = mock_open(read_data="".join(MockOperDispUsih))
    with patch("builtins.open", m):
        rel1 = OperDispUsih.read("./tests/mocks/arquivos/oper_disp_usih.py")
        rel2 = OperDispUsih.read("./tests/mocks/arquivos/oper_disp_usih.py")
        assert rel1 == rel2


def test_neq_oper_disp_usih():
    m: MagicMock = mock_open(read_data="".join(MockOperDispUsih))
    with patch("builtins.open", m):
        rel1 = OperDispUsih.read("./tests/mocks/arquivos/oper_disp_usih.py")
        rel2 = OperDispUsih.read("./tests/mocks/arquivos/oper_disp_usih.py")
        rel1.tabela.iloc[0, 0] = -1
        assert rel1 != rel2


def test_export_idecomp_libs():
    assert hasattr(idecomp, "libs")
    assert hasattr(idecomp.libs, "Indices")


def test_encoding_utf8_e_iso88591_csv(tmp_path: Path):
    utf8_file = tmp_path / "utf8.csv"
    conteudo_utf8 = "".join(MockOperDispUsih).replace(
        "Versão: 31.27", "Versão: 33"
    )
    utf8_file.write_bytes(conteudo_utf8.encode("utf-8"))
    rel_utf8 = OperDispUsih.read(str(utf8_file))
    assert rel_utf8.versao == "33"
    assert rel_utf8.tabela is not None and len(rel_utf8.tabela) > 0

    latin1_file = tmp_path / "latin1.csv"
    latin1_file.write_bytes("".join(MockOperDispUsih).encode("iso-8859-1"))
    rel_latin1 = OperDispUsih.read(str(latin1_file))
    assert rel_latin1.versao == "31.27"
    assert rel_latin1.tabela is not None and len(rel_latin1.tabela) > 0

    dec_file = tmp_path / "dec_latin1.csv"
    conteudo_dec = "".join(MockDecOperUsit).replace(
        "operacao", "operação"
    )
    dec_file.write_bytes(conteudo_dec.encode("iso-8859-1"))
    dec_rel = DecOperUsit.read(str(dec_file))
    assert dec_rel.versao == "31.14"
    assert dec_rel.tabela is not None and len(dec_rel.tabela) > 0
