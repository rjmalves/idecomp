from datetime import datetime
from typing import IO, Any

import numpy as np
import pandas as pd  # type: ignore[import-untyped]
from cfinterface.components.section import Section


class SecaoDadosMapcut(Section):
    """
    Registro com os dados da execução do caso existente no
    arquivo mapcut.
    """

    __slots__ = ["__contador_registro"]

    REGISTER_SIZE = 48020

    def __init__(
        self,
        previous: Any = None,
        next: Any = None,
        data: Any = None,
    ) -> None:
        super().__init__(previous, next, data)
        self.data = {
            "dados_gerais": [],  # registro 1
            "dados_caso": [],  # registro 2
            "dados_uhes": [],  # registro 3
            "dados_uhes_topologia": [],  # registro 4
            "dados_arvore": [],  # registro 5
            "dados_estagios": [],  # registro 6
            "dados_tempo_viagem": [],  # registros 7 e 8
            "dados_gnl": [],  # registros 9
            "dados_custos": [],  # registros 10
        }
        self.__contador_registro = 1

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, SecaoDadosMapcut):
            return False
        bloco: SecaoDadosMapcut = o
        if not all(
            [
                isinstance(self.data, dict),
                isinstance(o.data, dict),
            ]
        ):
            return False
        else:
            return self.data == bloco.data

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        # Leitura do primeiro registro (dados gerais)
        self.__le_primeiro_registro(file)
        # Leitura do segundo registro (dados do caso)
        self.__le_segundo_registro(file)
        # Leitura do terceiro registro (códigos UHEs)
        self.__le_terceiro_registro(file)
        # Leitura do quarto registro (dados cascatas UHEs)
        self.__le_quarto_registro(file)
        # Leitura do quinto registro (dados da árvore de cenários)
        self.__le_quinto_registro(file)
        # Leitura do sexto registro (dados gerais dos estágios)
        self.__le_sexto_registro(file)
        # Leitura do sétimo e oitavo registro (dados de tempo de viagem)
        self.__le_setimo_oitavo_registros(file)
        # Leitura do nono e décimo registro (dados de usinas gnl)
        self.__le_nono_decimo_registros(file)

    def __le_primeiro_registro(self, file: IO[Any]) -> None:
        tamanho_primeiro_bloco = 5
        dados_primeiro_bloco = np.frombuffer(
            file.read(tamanho_primeiro_bloco * 4),
            dtype=np.int32,
            count=tamanho_primeiro_bloco,
        )
        ncen = list(dados_primeiro_bloco)[-1]
        tamanho_segundo_bloco = int(ncen)
        dados_segundo_bloco = np.frombuffer(
            file.read(tamanho_segundo_bloco * 4),
            dtype=np.int32,
            count=tamanho_segundo_bloco,
        )
        dados = list(dados_primeiro_bloco) + list(dados_segundo_bloco)
        self.data["dados_gerais"] = list(dados)

    def __le_segundo_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho = 4
        dados = np.frombuffer(
            file.read(tamanho * 4),
            dtype=np.int32,
            count=tamanho,
        )
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_caso"] = list(dados)

    def __le_terceiro_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho = self.numero_uhes
        dados = np.frombuffer(
            file.read(tamanho * 4),
            dtype=np.int32,
            count=tamanho,
        )
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_uhes"] = list(dados)

    def __le_quarto_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho = self.numero_uhes
        dados = np.frombuffer(
            file.read(tamanho * 4),
            dtype=np.float32,
            count=tamanho,
        )
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_uhes_topologia"] = list(dados)

    def __le_quinto_registro(self, file: IO[Any]) -> None:
        self.__contador_registro = self.__contador_registro + 14
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho = self.numero_cenarios
        dados = np.frombuffer(
            file.read(tamanho * 4),
            dtype=np.int32,
            count=tamanho,
        )
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_arvore"] = list(dados)

    def __le_sexto_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho_primeiro_bloco = 5
        dados_primeiro_bloco = np.frombuffer(
            file.read(tamanho_primeiro_bloco * 4),
            dtype=np.int32,
            count=tamanho_primeiro_bloco,
        )
        nper = list(dados_primeiro_bloco)[1]
        nutv = list(dados_primeiro_bloco)[-2]
        tamanho_segundo_bloco = int(2 * nper)
        dados_segundo_bloco = np.frombuffer(
            file.read(tamanho_segundo_bloco * 4),
            dtype=np.int32,
            count=tamanho_segundo_bloco,
        )
        tamanho_terceiro_bloco = int(nutv * nper)
        dados_terceiro_bloco = np.frombuffer(
            file.read(tamanho_terceiro_bloco * 4),
            dtype=np.int32,
            count=tamanho_terceiro_bloco,
        )
        dados = (
            list(dados_primeiro_bloco)
            + list(dados_segundo_bloco)
            + list(dados_terceiro_bloco)
        )
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_estagios"] = list(dados)

    def __le_setimo_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho_primeiro_bloco = 3
        tamanho_segundo_bloco = 1
        dados_primeiro_bloco = np.frombuffer(
            file.read(tamanho_primeiro_bloco * 4),
            dtype=np.int32,
            count=tamanho_primeiro_bloco,
        )
        dados_segundo_bloco = np.frombuffer(
            file.read(tamanho_segundo_bloco * 8),
            dtype=np.float64,
            count=tamanho_segundo_bloco,
        )
        dados = list(dados_primeiro_bloco) + list(dados_segundo_bloco)
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_tempo_viagem"] += list(dados)

    def __le_oitavo_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho = 1
        dados_primeiro_bloco = np.frombuffer(
            file.read(tamanho * 4),
            dtype=np.int32,
            count=tamanho,
        )
        dados_segundo_bloco = np.frombuffer(
            file.read(tamanho * 8),
            dtype=np.float64,
            count=tamanho,
        )
        dados = list(dados_primeiro_bloco) + list(dados_segundo_bloco)
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_tempo_viagem"] += list(dados)

    def __le_setimo_oitavo_registros(self, file: IO[Any]) -> None:
        for uhe in range(1, self.numero_uhes_tempo_viagem + 1, 1):
            for est in range(1, self.numero_estagios + 1, 1):
                lags = self.lag_tempo_viagem_por_uhe[
                    (uhe - 1) * self.numero_estagios + (est - 1)
                ]
                for lag in range(0, lags + 1, 1):
                    if (est == 1) & (lag == 0):
                        self.__le_setimo_registro(file)
                    else:
                        self.__le_oitavo_registro(file)

    def __le_nono_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho_primeiro_bloco = 1
        dados_primeiro_bloco = np.frombuffer(
            file.read(tamanho_primeiro_bloco * 4),
            dtype=np.int32,
            count=tamanho_primeiro_bloco,
        )
        ngnl = int(dados_primeiro_bloco[0])
        if ngnl > 0:
            tamanho_segundo_bloco = 3 * ngnl
            dados_segundo_bloco = np.frombuffer(
                file.read(tamanho_segundo_bloco * 4),
                dtype=np.int32,
                count=tamanho_segundo_bloco,
            )
            numero_patamares = dados_segundo_bloco[2 * ngnl : 3 * ngnl]
            tamanho_terceiro_bloco = int(sum(int(p) for p in numero_patamares))
            dados_terceiro_bloco = np.frombuffer(
                file.read(tamanho_terceiro_bloco * 8),
                dtype=np.float64,
                count=tamanho_terceiro_bloco,
            )
            dados = (
                list(dados_primeiro_bloco)
                + list(dados_segundo_bloco)
                + list(dados_terceiro_bloco)
            )
        else:
            dados = list(dados_primeiro_bloco)
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_gnl"] += dados

    def __le_decimo_registro(self, file: IO[Any]) -> None:
        file.seek(self.__contador_registro * self.REGISTER_SIZE)
        tamanho = 6
        dados = np.frombuffer(
            file.read(tamanho * 8),
            dtype=np.float64,
            count=tamanho,
        )
        self.__contador_registro = self.__contador_registro + 1
        self.data["dados_custos"] += list(dados)

    def __le_nono_decimo_registros(self, file: IO[Any]) -> None:
        for _ in range(self.numero_estagios):
            self.__le_nono_registro(file)
            self.__le_decimo_registro(file)

    @property
    def numero_iteracoes(self) -> int:
        return self.data["dados_gerais"][0]

    @property
    def numero_cortes(self) -> int:
        return self.data["dados_gerais"][1]

    @property
    def numero_submercados(self) -> int:
        return self.data["dados_gerais"][2]

    @property
    def numero_uhes(self) -> int:
        return self.data["dados_gerais"][3]

    @property
    def numero_cenarios(self) -> int:
        return self.data["dados_gerais"][4]

    @property
    def registro_ultimo_corte_no(self) -> pd.DataFrame:
        lista_estagios: list[int] = []
        estagio = 1
        for no in range(1, self.numero_cenarios + 1):
            if no in self.indice_primeiro_no_estagio:
                index = self.indice_primeiro_no_estagio.index(no)
                estagio = index + 1
            lista_estagios = lista_estagios + [estagio]

        df_registro_ultimo_corte_no = pd.DataFrame(
            data={
                "no": list(range(1, self.numero_cenarios + 1)),
                "estagio": lista_estagios,
                "indice_ultimo_corte": self.data["dados_gerais"][
                    -self.numero_cenarios :
                ],
            }
        )
        return df_registro_ultimo_corte_no

    @property
    def tamanho_corte(self) -> int:
        return self.data["dados_caso"][0]

    @property
    def data_inicio(self) -> datetime:
        dia = self.data["dados_caso"][1]
        mes = self.data["dados_caso"][2]
        ano = self.data["dados_caso"][3]
        return datetime(year=ano, month=mes, day=dia)

    @property
    def codigos_uhes(self) -> list[Any]:
        return self.data["dados_uhes"]

    @property
    def codigos_uhes_jusante(self) -> list[Any]:
        return self.data["dados_uhes_topologia"]

    @property
    def indice_no_arvore(self) -> list[Any]:
        return self.data["dados_arvore"]

    @property
    def numero_estagios(self) -> int:
        return self.data["dados_estagios"][1]

    @property
    def numero_semanas(self) -> int:
        return self.data["dados_estagios"][2]

    @property
    def numero_uhes_tempo_viagem(self) -> int:
        return self.data["dados_estagios"][3]

    @property
    def maximo_lag_tempo_viagem(self) -> int:
        return self.data["dados_estagios"][4]

    @property
    def indice_primeiro_no_estagio(self) -> list[Any]:
        offset = 5
        return self.data["dados_estagios"][
            offset : (offset + self.numero_estagios)
        ]

    @property
    def patamares_por_estagio(self) -> list[Any]:
        offset = 4 + self.numero_estagios + 1
        patamares_estagio = self.data["dados_estagios"][
            offset : (offset + self.numero_estagios)
        ]
        return patamares_estagio

    @property
    def lag_tempo_viagem_por_uhe(self) -> list[Any]:
        total = self.numero_uhes_tempo_viagem * self.numero_estagios
        if total == 0:
            return []
        return self.data["dados_estagios"][-total:]

    @property
    def dados_tempo_viagem(self) -> pd.DataFrame:
        colunas = [
            "codigo_usina",
            "numero_horas",
            "estagio",
            "indice_lag",
            "coeficiente_amortecimento",
        ]
        offset = 0
        frames: list[pd.DataFrame] = []

        for u in range(self.numero_uhes_tempo_viagem):
            usina = int(self.data["dados_tempo_viagem"][offset])
            horas_tempo_viagem = int(
                self.data["dados_tempo_viagem"][offset + 1]
            )
            lags_usina = self.lag_tempo_viagem_por_uhe[
                u * self.numero_estagios : (u + 1) * self.numero_estagios
            ]
            n_pares = int(sum(int(lag) for lag in lags_usina)) + (
                self.numero_estagios
            )
            tamanho_bloco = 2 * n_pares + 2

            idx_lag = offset + 2
            idx_coef = offset + 3
            fim_bloco = offset + tamanho_bloco

            lags_tempo_viagem = [
                int(self.data["dados_tempo_viagem"][i])
                for i in range(idx_lag, fim_bloco, 2)
            ]
            coef_amortecimento = [
                float(self.data["dados_tempo_viagem"][i])
                for i in range(idx_coef, fim_bloco, 2)
            ]
            estagios_u = [
                est + 1
                for est, max_lag in enumerate(lags_usina)
                for _ in range(int(max_lag) + 1)
            ]

            offset += tamanho_bloco

            frames.append(
                pd.DataFrame(
                    {
                        "codigo_usina": np.repeat(
                            usina, len(lags_tempo_viagem)
                        ),
                        "numero_horas": np.repeat(
                            horas_tempo_viagem, len(lags_tempo_viagem)
                        ),
                        "estagio": estagios_u,
                        "indice_lag": lags_tempo_viagem,
                        "coeficiente_amortecimento": coef_amortecimento,
                    }
                )
            )
        if not frames:
            return pd.DataFrame(columns=colunas)
        return pd.concat(frames, ignore_index=True)

    @property
    def codigos_uhes_tempo_viagem(self) -> list[Any]:
        return self.dados_tempo_viagem["codigo_usina"].unique().tolist()

    @property
    def codigos_submercados_gnl(self) -> list[int]:
        return [
            int(c)
            for c in self.dados_gnl["codigo_submercado"].unique().tolist()
        ]

    @property
    def dados_gnl(self) -> pd.DataFrame:
        colunas = [
            "estagio",
            "numero_utes_gnl",
            "codigo_submercado",
            "indice_lag",
            "numero_patamares",
        ]
        offset = 0
        frames: list[pd.DataFrame] = []
        for est in range(self.numero_estagios):
            numero_utes_gnl = int(self.data["dados_gnl"][offset])
            codigos_submercados = [
                int(c)
                for c in self.data["dados_gnl"][
                    (offset + 1) : (offset + numero_utes_gnl + 1)
                ]
            ]
            lags_meses = [
                int(lag)
                for lag in self.data["dados_gnl"][
                    (offset + numero_utes_gnl + 1) : (
                        offset + 2 * numero_utes_gnl + 1
                    )
                ]
            ]
            numero_patamares = [
                int(p)
                for p in self.data["dados_gnl"][
                    (offset + 2 * numero_utes_gnl + 1) : (
                        offset + 3 * numero_utes_gnl + 1
                    )
                ]
            ]
            offset += int(1 + 3 * numero_utes_gnl + sum(numero_patamares))

            if numero_utes_gnl > 0:
                frames.append(
                    pd.DataFrame(
                        {
                            "estagio": np.repeat(est + 1, numero_utes_gnl),
                            "numero_utes_gnl": np.repeat(
                                numero_utes_gnl, numero_utes_gnl
                            ),
                            "codigo_submercado": codigos_submercados,
                            "indice_lag": lags_meses,
                            "numero_patamares": numero_patamares,
                        }
                    )
                )

        if not frames:
            return pd.DataFrame(columns=colunas)
        return pd.concat(frames, ignore_index=True)

    @property
    def dados_custos(self) -> pd.DataFrame:
        offset = 0
        df_custos = pd.DataFrame()
        for est in range(self.numero_estagios):
            dados_custos = {
                "estagio": [est + 1],
                "taxa_desconto": [self.data["dados_custos"][offset]],
                "parcela_custo_geracao_termica_minima": [
                    self.data["dados_custos"][offset + 1]
                ],
                "parcela_custo_contrato_importacao_minimo": [
                    self.data["dados_custos"][offset + 2]
                ],
                "parcela_custo_contrato_exportacao_minimo": [
                    self.data["dados_custos"][offset + 3]
                ],
                "geracao_termica_minima_sinalizada_gnl": [
                    self.data["dados_custos"][offset + 4]
                ],
                "geracao_termica_minima_gerada_gnl": [
                    self.data["dados_custos"][offset + 5]
                ],
            }
            offset = offset + 6
            df_custos = pd.concat([df_custos, pd.DataFrame(dados_custos)])
        return df_custos.reset_index(drop=True)
