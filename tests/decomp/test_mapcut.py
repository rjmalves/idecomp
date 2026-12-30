from io import BytesIO
from os.path import join
from unittest.mock import MagicMock, patch

import numpy as np
import pytest

from idecomp.decomp.mapcut import Mapcut
from idecomp.decomp.modelos.mapcut import SecaoDadosMapcut
from tests.mocks.mock_open import mock_open

ARQ_TESTE = "./tests/mocks/arquivos/mapcut.rv2"


def _construir_mapcut_sintetico(
    numero_estagios: int,
    indice_primeiro_no_estagio: list[int],
    numero_cenarios: int,
    lags_por_uhe: list[list[int]],
    codigos_uhes_tv: list[int],
    gnl_por_estagio: list[tuple[list[int], list[int], list[int]]],
) -> bytes:
    reg_size = SecaoDadosMapcut.REGISTER_SIZE
    regs: list[bytes] = []

    def _pad(payload: bytes) -> bytes:
        assert len(payload) <= reg_size
        return payload.ljust(reg_size, b"\x00")

    # Registro 1: dados gerais
    ultimo_corte = list(range(numero_cenarios, 0, -1))
    regs.append(
        _pad(
            np.array(
                [5, 10, 5, 1, numero_cenarios] + ultimo_corte, dtype=np.int32
            ).tobytes()
        )
    )
    # Registro 2: dados caso
    regs.append(_pad(np.array([26976, 1, 12, 2026], dtype=np.int32).tobytes()))
    # Registro 3: codigos UHEs
    regs.append(_pad(np.array([1], dtype=np.int32).tobytes()))
    # Registro 4: topologia UHEs
    regs.append(_pad(np.array([0.0], dtype=np.float32).tobytes()))
    # 14 registros de padding antes do registro 5
    regs.extend([b"\x00" * reg_size] * 14)
    # Registro 5: arvore
    regs.append(_pad(np.zeros(numero_cenarios, dtype=np.int32).tobytes()))
    # Registro 6: dados estagios
    n_tv = len(codigos_uhes_tv)
    max_lag = max((max(ls) for ls in lags_por_uhe), default=0)
    patamares = [3] * numero_estagios
    flat_lags = [lag for ls in lags_por_uhe for lag in ls]
    regs.append(
        _pad(
            np.array(
                [0, numero_estagios, max(1, numero_estagios - 1), n_tv, max_lag]
                + indice_primeiro_no_estagio
                + patamares
                + flat_lags,
                dtype=np.int32,
            ).tobytes()
        )
    )
    # Registros 7 e 8: tempo de viagem
    for cod_uhe, ls in zip(codigos_uhes_tv, lags_por_uhe):
        for est_idx, max_l in enumerate(ls):
            for lag in range(max_l + 1):
                coef = 0.1 * (est_idx + 1) + 0.01 * lag
                if est_idx == 0 and lag == 0:
                    regs.append(
                        _pad(
                            np.array(
                                [cod_uhe, 360, lag], dtype=np.int32
                            ).tobytes()
                            + np.array([coef], dtype=np.float64).tobytes()
                        )
                    )
                else:
                    regs.append(
                        _pad(
                            np.array([lag], dtype=np.int32).tobytes()
                            + np.array([coef], dtype=np.float64).tobytes()
                        )
                    )
    # Registros 9 e 10: GNL e custos
    for subs, lags_m, n_pats in gnl_por_estagio:
        ngnl = len(subs)
        payload = np.array(
            [ngnl] + subs + lags_m + n_pats, dtype=np.int32
        ).tobytes()
        if ngnl > 0:
            payload += np.zeros(sum(n_pats), dtype=np.float64).tobytes()
        regs.append(_pad(payload))
        regs.append(_pad(np.zeros(6, dtype=np.float64).tobytes()))

    return b"".join(regs)


def test_secao_dados_mapcut():
    r = SecaoDadosMapcut()
    with open(join(ARQ_TESTE), "rb") as fp:
        r.read(fp, storage="BINARY")

    assert r.numero_iteracoes == 21
    assert r.numero_cortes == 21 * 3
    assert r.numero_submercados == 5
    assert r.numero_uhes == 165
    assert r.numero_cenarios == 356
    assert r.registro_ultimo_corte_no.shape == (356, 3)
    assert r.tamanho_corte == 26976
    assert len(r.codigos_uhes) == 165
    assert len(r.codigos_uhes_jusante) == 165
    assert len(r.indice_no_arvore) == 356
    assert r.numero_estagios == 4
    assert r.numero_semanas == 3
    assert r.numero_uhes_tempo_viagem == 2
    assert r.maximo_lag_tempo_viagem == 3
    assert len(r.indice_primeiro_no_estagio) == 4
    assert r.patamares_por_estagio == [3] * 4
    assert len(r.lag_tempo_viagem_por_uhe) == 2 * 4
    assert len(r.codigos_uhes_tempo_viagem) == 2
    assert r.dados_tempo_viagem.shape == (32, 5)
    assert r.dados_tempo_viagem["codigo_usina"].value_counts().to_dict() == {
        156: 16,
        162: 16,
    }
    assert r.codigos_submercados_gnl == [1, 3]
    assert all(isinstance(c, int) for c in r.codigos_submercados_gnl)
    assert r.dados_gnl.shape == (4 * 2, 5)
    assert r.dados_custos.shape == (4, 7)


def test_atributos_encontrados_mapcut():
    m = Mapcut.read(ARQ_TESTE)

    assert m.numero_iteracoes is not None
    assert m.numero_cortes is not None
    assert m.numero_submercados is not None
    assert m.numero_uhes is not None
    assert m.numero_cenarios is not None
    assert m.tamanho_corte is not None
    assert m.codigos_uhes is not None
    assert m.codigos_uhes_jusante is not None
    assert m.indice_no_arvore is not None
    assert m.numero_estagios is not None
    assert m.numero_semanas is not None
    assert m.numero_uhes_tempo_viagem is not None
    assert m.maximo_lag_tempo_viagem is not None
    assert m.indice_primeiro_no_estagio is not None
    assert m.patamares_por_estagio is not None


def test_atributos_nao_encontrados_mapcut():
    m: MagicMock = mock_open(read_data=b"")
    with pytest.raises(ValueError):
        with patch("builtins.open", m):
            Mapcut.read(ARQ_TESTE)


def test_eq_mapcut():
    h1 = Mapcut.read(ARQ_TESTE)
    h2 = Mapcut.read(ARQ_TESTE)
    assert h1 == h2


@pytest.mark.parametrize("numero_estagios", [3, 6])
def test_mapcut_gnl_multi_estagios(numero_estagios: int):
    raw = _construir_mapcut_sintetico(
        numero_estagios=numero_estagios,
        indice_primeiro_no_estagio=list(range(1, numero_estagios + 1)),
        numero_cenarios=numero_estagios + 4,
        lags_por_uhe=[[2] * numero_estagios, [2] * numero_estagios],
        codigos_uhes_tv=[156, 162],
        gnl_por_estagio=[
            ([1, 3], [2, 2], [3, 3]) for _ in range(numero_estagios)
        ],
    )
    m = Mapcut.read(raw)
    assert m.codigos_submercados_gnl == [1, 3]
    assert all(isinstance(c, int) for c in m.codigos_submercados_gnl)
    assert m.dados_gnl is not None
    assert len(m.dados_gnl) == numero_estagios * 2
    assert sorted(m.dados_gnl["estagio"].unique().tolist()) == list(
        range(1, numero_estagios + 1)
    )
    assert m.dados_gnl["codigo_submercado"].tolist() == [1, 3] * numero_estagios


def test_mapcut_tempo_viagem_tres_uhes_lags_heterogeneos():
    lags = [
        [1, 2, 0],
        [0, 1, 2],
        [2, 0, 1],
    ]
    raw = _construir_mapcut_sintetico(
        numero_estagios=3,
        indice_primeiro_no_estagio=[1, 2, 3],
        numero_cenarios=5,
        lags_por_uhe=lags,
        codigos_uhes_tv=[101, 102, 103],
        gnl_por_estagio=[([1], [2], [3]) for _ in range(3)],
    )
    m = Mapcut.read(raw)
    df_tv = m.dados_tempo_viagem
    assert df_tv is not None
    esperado = sum(lag + 1 for ls in lags for lag in ls)
    assert len(df_tv) == esperado
    assert m.codigos_uhes_tempo_viagem == [101, 102, 103]
    for cod_uhe, ls in zip([101, 102, 103], lags):
        sub = df_tv[df_tv["codigo_usina"] == cod_uhe]
        assert len(sub) == sum(lag + 1 for lag in ls)
        est_esp = [est + 1 for est, ml in enumerate(ls) for _ in range(ml + 1)]
        assert sub["estagio"].tolist() == est_esp


def test_mapcut_registro_ultimo_corte_no_arvore_multicenario():
    raw = _construir_mapcut_sintetico(
        numero_estagios=4,
        indice_primeiro_no_estagio=[1, 2, 5, 13],
        numero_cenarios=16,
        lags_por_uhe=[],
        codigos_uhes_tv=[],
        gnl_por_estagio=[([], [], []) for _ in range(4)],
    )
    sec = SecaoDadosMapcut()
    sec.read(BytesIO(raw), storage="BINARY")
    esperado = [1] + [2] * 3 + [3] * 8 + [4] * 4
    assert sec.registro_ultimo_corte_no["estagio"].tolist() == esperado


def test_mapcut_sem_gnl_e_sem_tempo_viagem():
    raw = _construir_mapcut_sintetico(
        numero_estagios=3,
        indice_primeiro_no_estagio=[1, 2, 3],
        numero_cenarios=3,
        lags_por_uhe=[],
        codigos_uhes_tv=[],
        gnl_por_estagio=[([], [], []) for _ in range(3)],
    )
    m = Mapcut.read(raw)
    assert m.dados_gnl is not None and m.dados_gnl.empty
    assert m.codigos_submercados_gnl == []
    assert m.dados_tempo_viagem is not None and m.dados_tempo_viagem.empty
    assert m.codigos_uhes_tempo_viagem == []
    assert m.lag_tempo_viagem_por_uhe == []
