from typing import IO, Any

from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register
from numpy import abs

from idecomp.decomp.modelos.campos.fortranfloatfield import FortranFloatField
from idecomp.decomp.modelos.campos.fortranintegerfield import (
    FortranIntegerField,
)


def _ate_ultimo_valor(valores: list[float | None]) -> list[float | None]:
    # Mantém a posição de cada valor na lista, com None nos campos em branco
    # antes do último valor, e descarta os campos em branco ao final.
    fim = max(
        (i + 1 for i, v in enumerate(valores) if v is not None), default=0
    )
    return valores[:fim]


class TE(Register):
    """
    Registro que contém a usina modificada.
    """

    __slots__: list[str] = []

    IDENTIFIER = "TE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line([LiteralField(80, 4)])

    @property
    def titulo(self) -> str | None:
        """
        O único conteúdo do registro (título do estudo).

        :return: O título do estudo
        :rtype: str | None
        """
        return self.data[0]

    @titulo.setter
    def titulo(self, t: str) -> None:
        self.data[0] = t


class SB(Register):
    """
    Registro que contém o cadastro dos submercados.
    """

    __slots__: list[str] = []

    IDENTIFIER = "SB  "
    IDENTIFIER_DIGITS = 4
    LINE = Line([FortranIntegerField(2, 4), LiteralField(2, 9)])

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código de cadastro do submercado.

        :return: O código.
        :rtype: int | None]
        """
        return self.data[0]

    @codigo_submercado.setter
    def codigo_submercado(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def nome_submercado(self) -> str | None:
        """
        O nome de cadastro do submercado.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[1]

    @nome_submercado.setter
    def nome_submercado(self, n: str) -> None:
        self.data[1] = n


class UH(Register):
    """
    Registro que contém o cadastro das UHEs, com os seus volumes
    iniciais no estudo.
    """

    __slots__: list[str] = []

    IDENTIFIER = "UH  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranFloatField(10, 14, 2),
            FortranFloatField(10, 24, 2),
            FortranIntegerField(1, 39),
            FortranIntegerField(2, 44),
            FortranFloatField(10, 49, 2),
            FortranFloatField(10, 59, 2),
            FortranIntegerField(1, 69),
            LiteralField(2, 71),
        ]
    )

    @property
    def codigo_usina(self) -> int | None:
        """
        O código de cadastro da UHE.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def codigo_ree(self) -> int | None:
        """
        O REE de cadastro da UHE.

        :return: O REE.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_ree.setter
    def codigo_ree(self, n: int) -> None:
        self.data[1] = n

    @property
    def volume_inicial(self) -> float | None:
        """
        O volume inicial da UHE para o estudo.

        :return: O volume.
        :rtype: float | None
        """
        return self.data[2]

    @volume_inicial.setter
    def volume_inicial(self, v: float) -> None:
        self.data[2] = v

    @property
    def vazao_defluente_minima(self) -> float | None:
        """
        O vazão defluente mínima da usina em m3/s.

        :return: A vazão em m3/s.
        :rtype: float | None
        """
        return self.data[3]

    @vazao_defluente_minima.setter
    def vazao_defluente_minima(self, v: float) -> None:
        self.data[3] = v

    @property
    def evaporacao(self) -> int | None:
        """
        A consideração ou não de evaporação para a UHE.

        :return: A consideração.
        :rtype: int | None
        """
        return self.data[4]

    @evaporacao.setter
    def evaporacao(self, e: int) -> None:
        self.data[4] = e

    @property
    def estagio_inicio_producao(self) -> int | None:
        """
        Estágio a partir da qual a usina começa a produzir energia.

        :return: O índice do estágio.
        :rtype: int | None
        """
        return self.data[5]

    @estagio_inicio_producao.setter
    def estagio_inicio_producao(self, e: int) -> None:
        self.data[5] = e

    @property
    def volume_morto_inicial(self) -> float | None:
        """
        Volume morto inicial da usina.

        :return: O volume em hm3.
        :rtype: float | None
        """
        return self.data[6]

    @volume_morto_inicial.setter
    def volume_morto_inicial(self, e: float) -> None:
        self.data[6] = e

    @property
    def limite_superior_vertimento(self) -> float | None:
        """
        O limite superior para vertimento da usina.

        :return: O limite em m3/s.
        :rtype: float | None
        """
        return self.data[7]

    @limite_superior_vertimento.setter
    def limite_superior_vertimento(self, e: float) -> None:
        self.data[7] = e

    @property
    def balanco_hidrico_patamar(self) -> int | None:
        """
        Consideração do balanço hídrico por patamar.

        :return: A consideração, ou não.
        :rtype: int | None
        """
        return self.data[8]

    @balanco_hidrico_patamar.setter
    def balanco_hidrico_patamar(self, e: int) -> None:
        self.data[8] = e

    @property
    def configuracao_newave(self) -> str | None:
        """
        Sinaliza a existência da usina na configuração
        do NEWAVE, para compatibilização.

        :return: A existência da usina na configuração.
        :rtype: str | None
        """
        return self.data[9]

    @configuracao_newave.setter
    def configuracao_newave(self, e: str) -> None:
        self.data[9] = e


class CT(Register):
    """
    Registro que contém o cadastro das usinas termelétricas com
    os seus custos e capacidades.

    """

    __slots__: list[str] = []

    IDENTIFIER = "CT  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            LiteralField(10, 14),
            FortranIntegerField(2, 24),
            FortranFloatField(5, 29, 2),
            FortranFloatField(5, 34, 2),
            FortranFloatField(10, 39, 2, implied_decimals=2),
            FortranFloatField(5, 49, 2),
            FortranFloatField(5, 54, 2),
            FortranFloatField(10, 59, 2, implied_decimals=2),
            FortranFloatField(5, 69, 2),
            FortranFloatField(5, 74, 2),
            FortranFloatField(10, 79, 2, implied_decimals=2),
            FortranFloatField(5, 89, 2),
            FortranFloatField(5, 94, 2),
            FortranFloatField(10, 99, 2, implied_decimals=2),
            FortranFloatField(5, 109, 2),
            FortranFloatField(5, 114, 2),
            FortranFloatField(10, 119, 2, implied_decimals=2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código de cadastro da UTE.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, codigo: int) -> None:
        self.data[0] = codigo

    @property
    def codigo_submercado(self) -> int | None:
        """
        O submercado de cadastro da UTE.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, submercado: int) -> None:
        self.data[1] = submercado

    @property
    def nome_usina(self) -> str | None:
        """
        O nome de cadastro da UTE.

        :return: O nome como uma `str`.
        :rtype: str | None
        """
        return self.data[2]

    @nome_usina.setter
    def nome_usina(self, nome: str) -> None:
        self.data[2] = nome

    @property
    def estagio(self) -> str | None:
        """
        O estágio associado às propriedades cadastradas.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[3]

    @estagio.setter
    def estagio(self, estagio: int) -> None:
        self.data[3] = estagio

    @property
    def inflexibilidade(self) -> list[float | None] | None:
        """
        A inflexibilidade da UTE por patamar.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: A inflexibilidade.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[4::3])

    @inflexibilidade.setter
    def inflexibilidade(self, inflex: list[float | None]) -> None:
        self.__atualiza_dados_lista(inflex, 4, 3)

    @property
    def disponibilidade(self) -> list[float | None] | None:
        """
        A disponibilidade da UTE por patamar.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: A disponibilidade.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[5::3])

    @disponibilidade.setter
    def disponibilidade(self, disp: list[float | None]) -> None:
        self.__atualiza_dados_lista(disp, 5, 3)

    @property
    def cvu(self) -> list[float | None] | None:
        """
        O CVU da UTE por patamar.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: O CVU.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[6::3])

    @cvu.setter
    def cvu(self, cvu: list[float | None]) -> None:
        self.__atualiza_dados_lista(cvu, 6, 3)


class UE(Register):
    """
    Registro que contém o cadastro das estações de bombeamento
    (usinas elevatórias).
    """

    __slots__: list[str] = []

    IDENTIFIER = "UE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            LiteralField(12, 14),
            FortranIntegerField(3, 29),
            FortranIntegerField(3, 34),
            FortranFloatField(10, 39, 1),
            FortranFloatField(10, 49, 1),
            FortranFloatField(10, 59, 2),
        ]
    )

    @property
    def codigo_usina(self) -> int | None:
        """
        O código de cadastro da UE.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def codigo_submercado(self) -> int | None:
        """
        O submercado de cadastro da UE, conforme registro SB.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, n: int) -> None:
        self.data[1] = n

    @property
    def nome_usina(self) -> str | None:
        """
        O nome da estação de bombeamento.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[2]

    @nome_usina.setter
    def nome_usina(self, v: str) -> None:
        self.data[2] = v

    @property
    def codigo_usina_montante(self) -> int | None:
        """
        O código da UHE a montante, conforme registro UH.

        :return: O código.
        :rtype: int | None
        """
        return self.data[3]

    @codigo_usina_montante.setter
    def codigo_usina_montante(self, v: int) -> None:
        self.data[3] = v

    @property
    def codigo_usina_jusante(self) -> int | None:
        """
        O código da UHE a jusante, conforme registro UH.

        :return: O código.
        :rtype: int | None
        """
        return self.data[4]

    @codigo_usina_jusante.setter
    def codigo_usina_jusante(self, e: int) -> None:
        self.data[4] = e

    @property
    def vazao_minima_bombeavel(self) -> float | None:
        """
        A vazão mínima bombeável.

        :return: A vazão em m3/s
        :rtype: float | None
        """
        return self.data[5]

    @vazao_minima_bombeavel.setter
    def vazao_minima_bombeavel(self, e: float) -> None:
        self.data[5] = e

    @property
    def vazao_maxima_bombeavel(self) -> float | None:
        """
        A vazão mínima bombeável.

        :return: A vazão em m3/s
        :rtype: float | None
        """
        return self.data[6]

    @vazao_maxima_bombeavel.setter
    def vazao_maxima_bombeavel(self, e: float) -> None:
        self.data[6] = e

    @property
    def taxa_consumo(self) -> float | None:
        """
        A taxa de consumo.

        :return: A taxa em MWmed/m3/s.
        :rtype: float | None
        """
        return self.data[7]

    @taxa_consumo.setter
    def taxa_consumo(self, e: float) -> None:
        self.data[7] = e


class DP(Register):
    """
    Registro que contém o cadastro das durações dos patamares.

    """

    __slots__: list[str] = []

    IDENTIFIER = "DP  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(1, 14),
            FortranFloatField(10, 19, 1),
            FortranFloatField(10, 29, 1),
            FortranFloatField(10, 39, 1),
            FortranFloatField(10, 49, 1),
            FortranFloatField(10, 59, 1),
            FortranFloatField(10, 69, 1),
            FortranFloatField(10, 79, 1),
            FortranFloatField(10, 89, 1),
            FortranFloatField(10, 99, 1),
            FortranFloatField(10, 109, 1),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado às durações especificadas.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[0]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[0] = e

    @property
    def codigo_submercado(self) -> int | None:
        """
        O submercado associado às durações especificadas.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, sub: int) -> None:
        self.data[1] = sub

    @property
    def numero_patamares(self) -> int | None:
        """
        O número de patamares.

        :return: O número de patamares.
        :rtype: int | None
        """
        return self.data[2]

    @numero_patamares.setter
    def numero_patamares(self, n: int) -> None:
        self.data[2] = n

    @property
    def carga(self) -> list[float | None] | None:
        """
        A carga em Mwmed pata cada patamar de carga

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: A carga.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[3::2])

    @carga.setter
    def carga(self, c: list[float | None]) -> None:
        self.__atualiza_dados_lista(c, 3, 2)

    @property
    def duracao(self) -> list[float | None] | None:
        """
        A duração de cada patamar de carga em horas

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: A duração em horas.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[4::2])

    @duracao.setter
    def duracao(self, d: list[float | None]) -> None:
        self.__atualiza_dados_lista(d, 4, 2)


class PQ(Register):
    """
    Registro que contém o cadastro da geração por pequenas usinas.

    """

    __slots__: list[str] = []

    IDENTIFIER = "PQ  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(10, 4),
            FortranIntegerField(2, 14),
            FortranIntegerField(2, 19),
            FortranFloatField(5, 24, 4, compact=True),
            FortranFloatField(5, 29, 4, compact=True),
            FortranFloatField(5, 34, 4, compact=True),
            FortranFloatField(5, 39, 4, compact=True),
            FortranFloatField(5, 44, 4, compact=True),
            FortranFloatField(5, 49, 4, compact=True),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def nome(self) -> str | None:
        """
        O nome da geração.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[0]

    @nome.setter
    def nome(self, nome: str) -> None:
        self.data[0] = nome

    @property
    def codigo_submercado(self) -> int | None:
        """
        O submercado associado à geração.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, sub: int) -> None:
        self.data[1] = sub

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado à geração.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[2]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[2] = e

    @property
    def geracao(self) -> list[float | None] | None:
        """
        A geração em Mwmed para cada patamar de carga.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: A geração.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[3:8])

    @geracao.setter
    def geracao(self, c: list[float | None]) -> None:
        self.__atualiza_dados_lista(c, 3, 1)


class CD(Register):
    """
    Registro que contém o cadastro dos custos de déficit.

    """

    __slots__: list[str] = []

    IDENTIFIER = "CD  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            FortranIntegerField(2, 9),
            LiteralField(10, 14),
            FortranIntegerField(2, 24),
            FortranFloatField(5, 29, 1),
            FortranFloatField(10, 34, 2, implied_decimals=2),
            FortranFloatField(5, 44, 1),
            FortranFloatField(10, 49, 2, implied_decimals=2),
            FortranFloatField(5, 59, 1),
            FortranFloatField(10, 64, 2, implied_decimals=2),
            FortranFloatField(5, 74, 1),
            FortranFloatField(10, 79, 2, implied_decimals=2),
            FortranFloatField(5, 89, 1),
            FortranFloatField(10, 94, 2, implied_decimals=2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_curva(self) -> int | None:
        """
        O código da curva de déficit.

        :return: O código da curva.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_curva.setter
    def codigo_curva(self, n: int) -> None:
        self.data[0] = n

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado associado.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[1] = s

    @property
    def nome_curva(self) -> str | None:
        """
        O nome da curva de déficit

        :return: O nome.
        :rtype: str | None
        """
        return self.data[2]

    @nome_curva.setter
    def nome_curva(self, n: str) -> None:
        self.data[2] = n

    @property
    def estagio(self) -> int | None:
        """
        O estágio de vigência do custo de déficit

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[3]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[3] = e

    @property
    def limite_superior(self) -> list[float | None] | None:
        """
        O limite superior para consideração dos custos.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: Os limites.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[4::2])

    @limite_superior.setter
    def limite_superior(self, lim: list[float | None]) -> None:
        self.__atualiza_dados_lista(lim, 4, 2)

    @property
    def custo(self) -> list[float | None] | None:
        """
        O custo de déficit.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: O custo.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[5::2])

    @custo.setter
    def custo(self, cus: list[float | None]) -> None:
        self.__atualiza_dados_lista(cus, 5, 2)


class RI(Register):
    """
    Registro que contém as restrições de Itaipu.

    """

    __slots__: list[str] = []

    IDENTIFIER = "RI  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(3, 8),
            FortranIntegerField(3, 12),
            FortranFloatField(7, 16, 1),
            FortranFloatField(7, 23, 1),
            FortranFloatField(7, 30, 1),
            FortranFloatField(7, 37, 1),
            FortranFloatField(7, 44, 1),
            FortranFloatField(7, 51, 1),
            FortranFloatField(7, 58, 1),
            FortranFloatField(7, 65, 1),
            FortranFloatField(7, 72, 1),
            FortranFloatField(7, 79, 1),
            FortranFloatField(7, 86, 1),
            FortranFloatField(7, 93, 1),
            FortranFloatField(7, 100, 1),
            FortranFloatField(7, 107, 1),
            FortranFloatField(7, 114, 1),
            FortranFloatField(7, 121, 1),
            FortranFloatField(7, 128, 1),
            FortranFloatField(7, 135, 1),
            FortranFloatField(7, 142, 1),
            FortranFloatField(7, 149, 1),
            FortranFloatField(7, 156, 1),
            FortranFloatField(7, 163, 1),
            FortranFloatField(7, 170, 1),
            FortranFloatField(7, 177, 1),
            FortranFloatField(7, 184, 1),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da usina de Itaipu.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, codigo: int) -> None:
        self.data[0] = codigo

    @property
    def estagio(self) -> int | None:
        """
        O índice do estágio.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, estagio: int) -> None:
        self.data[1] = estagio

    @property
    def codigo_submercado(self) -> int | None:
        """
        O submercado que representa o Sudeste.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[2]

    @codigo_submercado.setter
    def codigo_submercado(self, submercado: int) -> None:
        self.data[2] = submercado

    @property
    def geracao_minima_60_hz(self) -> list[float] | None:
        """
        A geração mínima de Itaipu 60 Hz.

        :return: As gerações mínimas (60 Hz).
        :rtype: list[float] | None
        """
        return self.data[3::5]

    @geracao_minima_60_hz.setter
    def geracao_minima_60_hz(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 3, 5)

    @property
    def geracao_maxima_60_hz(self) -> list[float] | None:
        """
        A geração máxima de Itaipu 60 Hz.

        :return: As gerações máximas (60 Hz).
        :rtype: list[float] | None
        """
        return self.data[4::5]

    @geracao_maxima_60_hz.setter
    def geracao_maxima_60_hz(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 4, 5)

    @property
    def geracao_minima_50_hz(self) -> list[float] | None:
        """
        A geração mínima de Itaipu 50 Hz.

        :return: As gerações mínimas (50 Hz).
        :rtype: list[float] | None
        """
        return self.data[5::5]

    @geracao_minima_50_hz.setter
    def geracao_minima_50_hz(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 5, 5)

    @property
    def geracao_maxima_50_hz(self) -> list[float] | None:
        """
        A geração máxima de Itaipu 50 Hz.

        :return: As gerações mínimas (50 Hz).
        :rtype: list[float] | None
        """
        return self.data[6::5]

    @geracao_maxima_50_hz.setter
    def geracao_maxima_50_hz(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 6, 5)

    @property
    def carga_ande(self) -> list[float] | None:
        """
        A carga da ANDE.

        :return: As cargas da ANDE.
        :rtype: list[float] | None
        """
        return self.data[7::5]

    @carga_ande.setter
    def carga_ande(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 7, 5)


class IA(Register):
    """
    Registro que contém os limites de intercâmbio entre os subsistemas.

    """

    __slots__: list[str] = []

    IDENTIFIER = "IA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            LiteralField(2, 9),
            LiteralField(2, 14),
            FortranIntegerField(1, 17),
            FortranFloatField(10, 19, 2),
            FortranFloatField(10, 29, 2),
            FortranFloatField(10, 39, 2),
            FortranFloatField(10, 49, 2),
            FortranFloatField(10, 59, 2),
            FortranFloatField(10, 69, 2),
            FortranFloatField(10, 79, 2),
            FortranFloatField(10, 89, 2),
            FortranFloatField(10, 99, 2),
            FortranFloatField(10, 109, 2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def estagio(self) -> int | None:
        """
        O índice do estágio.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[0]

    @estagio.setter
    def estagio(self, t: int) -> None:
        self.data[0] = t

    @property
    def nome_submercado_de(self) -> str | None:
        """
        O nome do submercado de origem.

        :return: O submercado.
        :rtype: str | None
        """
        return self.data[1]

    @nome_submercado_de.setter
    def nome_submercado_de(self, t: str) -> None:
        self.data[1] = t

    @property
    def nome_submercado_para(self) -> str | None:
        """
        O nome do submercado de destino.

        :return: O submercado.
        :rtype: str | None
        """
        return self.data[2]

    @nome_submercado_para.setter
    def nome_submercado_para(self, t: str) -> None:
        self.data[2] = t

    @property
    def limite_de_para(self) -> list[float] | None:
        """
        Os limites de intercâmbio no sentido de -> para, por patamar.

        :return: Os limites por patamar.
        :rtype: list[float] | None
        """
        return self.data[4::2]

    @limite_de_para.setter
    def limite_de_para(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 4, 2)

    @property
    def limite_para_de(self) -> list[float] | None:
        """
        Os limites de intercâmbio no sentido para -> de, por patamar.

        :return: Os limites por patamar.
        :rtype: list[float] | None
        """
        return self.data[5::2]

    @limite_para_de.setter
    def limite_para_de(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 5, 2)


class TX(Register):
    """
    Registro que contém a taxa de desconto anual do modelo.
    """

    __slots__: list[str] = []

    IDENTIFIER = "TX  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranFloatField(5, 4, 3),
        ]
    )

    @property
    def taxa(self) -> float | None:
        """
        A taxa de desconto em % utilizada no estudo.

        :return: A taxa.
        :rtype: float | None
        """
        return self.data[0]

    @taxa.setter
    def taxa(self, t: float) -> None:
        self.data[0] = t


class GP(Register):
    """
    Registro que contém o gap de tolerância para convergência.
    """

    __slots__: list[str] = []

    IDENTIFIER = "GP  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranFloatField(10, 4, 6),
        ]
    )

    @property
    def gap(self) -> float | None:
        """
        O gap considerado para convergência no estudo

        :return: O gap.
        :rtype: float | None
        """
        return self.data[0]

    @gap.setter
    def gap(self, g: float) -> None:
        self.data[0] = g


class NI(Register):
    """
    Registro que contém o número máximo de iterações do modelo.
    """

    __slots__: list[str] = []

    IDENTIFIER = "NI  "
    IDENTIFIER_DIGITS = 4
    LINE = Line([FortranIntegerField(3, 4), FortranIntegerField(1, 8)])

    @property
    def iteracoes(self) -> int | None:
        """
        O número máximo de iterações do modelo no estudo

        :return: O número de iterações.
        :rtype: int | None
        """
        return self.data[0]

    @iteracoes.setter
    def iteracoes(self, i: int) -> None:
        self.data[0] = i

    @property
    def tipo_limite(self) -> int | None:
        """
        Se o número de interações fornecido é mínimo ou máximo.

        :return: O tipo de limite de iterações
        :rtype: int | None
        """
        return self.data[1]

    @tipo_limite.setter
    def tipo_limite(self, i: int) -> None:
        self.data[1] = i


class DT(Register):
    """
    Registro que contém a data de referência do estudo.
    """

    __slots__: list[str] = []

    IDENTIFIER = "DT  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(4, 14),
        ]
    )

    @property
    def dia(self) -> int | None:
        """
        O dia de referência para realização do estudo

        :return: O dia
        :rtype: int | None
        """
        return self.data[0]

    @dia.setter
    def dia(self, d: int) -> None:
        self.data[0] = d

    @property
    def mes(self) -> int | None:
        """
        O mês de referência para realização do estudo

        :return: O mês
        :rtype: int | None
        """
        return self.data[1]

    @mes.setter
    def mes(self, m: int) -> None:
        self.data[1] = m

    @property
    def ano(self) -> int | None:
        """
        O ano de referência para realização do estudo

        :return: O ano
        :rtype: int | None
        """
        return self.data[2]

    @ano.setter
    def ano(self, a: int) -> None:
        self.data[2] = a


class MP(Register):
    """
    Registro que contém as manutenções programadas das UHEs.

    """

    __slots__: list[str] = []

    IDENTIFIER = "MP  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 7),
            FortranFloatField(5, 9, 3),
            FortranFloatField(5, 14, 3),
            FortranFloatField(5, 19, 3),
            FortranFloatField(5, 24, 3),
            FortranFloatField(5, 29, 3),
            FortranFloatField(5, 34, 3),
            FortranFloatField(5, 39, 3),
            FortranFloatField(5, 44, 3),
            FortranFloatField(5, 49, 3),
            FortranFloatField(5, 54, 3),
            FortranFloatField(5, 59, 3),
            FortranFloatField(5, 64, 3),
            FortranFloatField(5, 69, 3),
            FortranFloatField(5, 74, 3),
            FortranFloatField(5, 79, 3),
            FortranFloatField(5, 84, 3),
            FortranFloatField(5, 89, 3),
            FortranFloatField(5, 94, 3),
            FortranFloatField(5, 99, 3),
            FortranFloatField(5, 104, 3),
            FortranFloatField(5, 109, 3),
            FortranFloatField(5, 114, 3),
            FortranFloatField(5, 119, 3),
            FortranFloatField(5, 124, 3),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE associada às manutenções programadas.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def frequencia(self) -> int | None:
        """
        A frequência quando se trata da UHE Itaipu.

        :return: A frequência como `int`.
        """
        return self.data[1]

    @frequencia.setter
    def frequencia(self, c: int) -> None:
        self.data[1] = c

    @property
    def manutencao(self) -> list[float | None] | None:
        """
        Os fatores de manutenção programada por estágio do
        estudo. A posição na lista indica a qual estágio
        ele está associada [e1, e2, e3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: As manutenções.
        :type: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[2::])

    @manutencao.setter
    def manutencao(self, m: list[float | None]) -> None:
        self.__atualiza_dados_lista(m, 2, 1)


class MT(Register):
    """
    Registro que contém as manutenções programadas das UTEs.

    """

    __slots__: list[str] = []

    IDENTIFIER = "MT  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranFloatField(5, 14, 3),
            FortranFloatField(5, 19, 3),
            FortranFloatField(5, 24, 3),
            FortranFloatField(5, 29, 3),
            FortranFloatField(5, 34, 3),
            FortranFloatField(5, 39, 3),
            FortranFloatField(5, 44, 3),
            FortranFloatField(5, 49, 3),
            FortranFloatField(5, 54, 3),
            FortranFloatField(5, 59, 3),
            FortranFloatField(5, 64, 3),
            FortranFloatField(5, 69, 3),
            FortranFloatField(5, 74, 3),
            FortranFloatField(5, 79, 3),
            FortranFloatField(5, 84, 3),
            FortranFloatField(5, 89, 3),
            FortranFloatField(5, 94, 3),
            FortranFloatField(5, 99, 3),
            FortranFloatField(5, 104, 3),
            FortranFloatField(5, 109, 3),
            FortranFloatField(5, 114, 3),
            FortranFloatField(5, 119, 3),
            FortranFloatField(5, 124, 3),
            FortranFloatField(5, 129, 3),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UTE associada às manutenções programadas.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado ao qual a UTE pertence.

        :return: O código como `int`.
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, c: int) -> None:
        self.data[1] = c

    @property
    def manutencao(self) -> list[float | None] | None:
        """
        Os fatores de manutenção programada por estágio do
        estudo. A posição na lista indica a qual estágio
        ele está associada [e1, e2, e3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: As manutenções.
        :type: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[2::])

    @manutencao.setter
    def manutencao(self, m: list[float | None]) -> None:
        self.__atualiza_dados_lista(m, 2, 1)


class FD(Register):
    """
    Registro que contém os fatores de disponibilidade das UHEs.

    """

    __slots__: list[str] = []

    IDENTIFIER = "FD  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 7),
            FortranFloatField(5, 9, 3),
            FortranFloatField(5, 14, 3),
            FortranFloatField(5, 19, 3),
            FortranFloatField(5, 24, 3),
            FortranFloatField(5, 29, 3),
            FortranFloatField(5, 34, 3),
            FortranFloatField(5, 39, 3),
            FortranFloatField(5, 44, 3),
            FortranFloatField(5, 49, 3),
            FortranFloatField(5, 54, 3),
            FortranFloatField(5, 59, 3),
            FortranFloatField(5, 64, 3),
            FortranFloatField(5, 69, 3),
            FortranFloatField(5, 74, 3),
            FortranFloatField(5, 79, 3),
            FortranFloatField(5, 84, 3),
            FortranFloatField(5, 89, 3),
            FortranFloatField(5, 94, 3),
            FortranFloatField(5, 99, 3),
            FortranFloatField(5, 104, 3),
            FortranFloatField(5, 109, 3),
            FortranFloatField(5, 114, 3),
            FortranFloatField(5, 119, 3),
            FortranFloatField(5, 124, 3),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE associada aos fatores de disponibilidade.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def frequencia(self) -> int | None:
        """
        A frequência quando se trata da UHE Itaipu.

        :return: A frequência como `int`.
        """
        return self.data[1]

    @frequencia.setter
    def frequencia(self, c: int) -> None:
        self.data[1] = c

    @property
    def fator(self) -> list[float | None] | None:
        """
        Os fatores de disponibilidade por estágio do
        estudo. A posição na lista indica a qual estágio
        ele está associada [e1, e2, e3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: Os fatores.
        :type: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[2::])

    @fator.setter
    def fator(self, m: list[float | None]) -> None:
        self.__atualiza_dados_lista(m, 2, 1)


class VE(Register):
    """
    Registro que contém os volumes de espera das UHEs.

    """

    __slots__: list[str] = []

    IDENTIFIER = "VE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(5, 9, 2),
            FortranFloatField(5, 14, 2),
            FortranFloatField(5, 19, 2),
            FortranFloatField(5, 24, 2),
            FortranFloatField(5, 29, 2),
            FortranFloatField(5, 34, 2),
            FortranFloatField(5, 39, 2),
            FortranFloatField(5, 44, 2),
            FortranFloatField(5, 49, 2),
            FortranFloatField(5, 54, 2),
            FortranFloatField(5, 59, 2),
            FortranFloatField(5, 64, 2),
            FortranFloatField(5, 69, 2),
            FortranFloatField(5, 74, 2),
            FortranFloatField(5, 79, 2),
            FortranFloatField(5, 84, 2),
            FortranFloatField(5, 89, 2),
            FortranFloatField(5, 94, 2),
            FortranFloatField(5, 99, 2),
            FortranFloatField(5, 104, 2),
            FortranFloatField(5, 109, 2),
            FortranFloatField(5, 114, 2),
            FortranFloatField(5, 119, 2),
            FortranFloatField(5, 124, 2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da usina associada ao volume.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def volume(self) -> list[float | None] | None:
        """
        O volume de espera por estagio.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: O volume.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[1:])

    @volume.setter
    def volume(self, cus: list[float | None]) -> None:
        self.__atualiza_dados_lista(cus, 1, 1)


class VM(Register):
    """
    Registro que contém as taxas de enchimento de volume morto de uma
    UHE, por estágio do estudo.

    É fornecido para cada UHE com previsão de enchimento de volume
    morto, seguido do registro :class:`DF` da mesma UHE.
    """

    __slots__: list[str] = []

    IDENTIFIER = "VM  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(5, 9, 2),
            FortranFloatField(5, 14, 2),
            FortranFloatField(5, 19, 2),
            FortranFloatField(5, 24, 2),
            FortranFloatField(5, 29, 2),
            FortranFloatField(5, 34, 2),
            FortranFloatField(5, 39, 2),
            FortranFloatField(5, 44, 2),
            FortranFloatField(5, 49, 2),
            FortranFloatField(5, 54, 2),
            FortranFloatField(5, 59, 2),
            FortranFloatField(5, 64, 2),
            FortranFloatField(5, 69, 2),
            FortranFloatField(5, 74, 2),
            FortranFloatField(5, 79, 2),
            FortranFloatField(5, 84, 2),
            FortranFloatField(5, 89, 2),
            FortranFloatField(5, 94, 2),
            FortranFloatField(5, 99, 2),
            FortranFloatField(5, 104, 2),
            FortranFloatField(5, 109, 2),
            FortranFloatField(5, 114, 2),
            FortranFloatField(5, 119, 2),
            FortranFloatField(5, 124, 2),
        ]
    )

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE em enchimento de volume morto, conforme o registro UH.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def taxa_enchimento(self) -> list[float | None] | None:
        """
        As taxas de enchimento de volume morto, em m3/s, por estágio do
        estudo até a entrada em operação da UHE ou até o estágio final.
        A posição na lista indica a qual estágio a taxa está associada
        [e1, e2, e3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: As taxas.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[1:])

    @taxa_enchimento.setter
    def taxa_enchimento(self, t: list[float | None]) -> None:
        self.data[1:] = [*t, *[None] * (len(self.data) - 1 - len(t))]


class DF(Register):
    """
    Registro que contém as descargas de fundo de uma UHE durante o
    enchimento de volume morto, por estágio do estudo.

    A descarga de fundo impõe uma defluência mínima obrigatória. Para
    fixar a defluência, devem ser usadas as restrições hidráulicas RHQ.
    """

    __slots__: list[str] = []

    IDENTIFIER = "DF  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(5, 9, 2),
            FortranFloatField(5, 14, 2),
            FortranFloatField(5, 19, 2),
            FortranFloatField(5, 24, 2),
            FortranFloatField(5, 29, 2),
            FortranFloatField(5, 34, 2),
            FortranFloatField(5, 39, 2),
            FortranFloatField(5, 44, 2),
            FortranFloatField(5, 49, 2),
            FortranFloatField(5, 54, 2),
            FortranFloatField(5, 59, 2),
            FortranFloatField(5, 64, 2),
            FortranFloatField(5, 69, 2),
            FortranFloatField(5, 74, 2),
            FortranFloatField(5, 79, 2),
            FortranFloatField(5, 84, 2),
            FortranFloatField(5, 89, 2),
            FortranFloatField(5, 94, 2),
            FortranFloatField(5, 99, 2),
            FortranFloatField(5, 104, 2),
            FortranFloatField(5, 109, 2),
            FortranFloatField(5, 114, 2),
            FortranFloatField(5, 119, 2),
            FortranFloatField(5, 124, 2),
        ]
    )

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE em enchimento de volume morto, conforme o registro UH.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def vazao_defluente_minima(self) -> list[float | None] | None:
        """
        As vazões defluentes mínimas obrigatórias, em m3/s, por estágio
        do estudo durante o enchimento de volume morto. A posição na
        lista indica a qual estágio a vazão está associada
        [e1, e2, e3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: As vazões.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[1:])

    @vazao_defluente_minima.setter
    def vazao_defluente_minima(self, v: list[float | None]) -> None:
        self.data[1:] = [*v, *[None] * (len(self.data) - 1 - len(v))]


class RE(Register):
    """
    Registro que contém os cadastros de restrições elétricas.
    """

    __slots__: list[str] = []

    IDENTIFIER = "RE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4, preferred_size=3),
            FortranIntegerField(2, 9),
            FortranIntegerField(2, 14),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código de cadastro para a restrição

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio_inicial(self) -> int | None:
        """
        O estágio inicial para consideração da restrição

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio_inicial.setter
    def estagio_inicial(self, e: int) -> None:
        self.data[1] = e

    @property
    def estagio_final(self) -> int | None:
        """
        O estágio final para consideração da restrição

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[2]

    @estagio_final.setter
    def estagio_final(self, e: int) -> None:
        self.data[2] = e


class LU(Register):
    """
    Registro que contém os cadastros de limites das restrições elétricas.

    """

    __slots__: list[str] = []

    IDENTIFIER = "LU  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4, preferred_size=3),
            FortranIntegerField(2, 9),
            FortranFloatField(10, 14, 2),
            FortranFloatField(10, 24, 2),
            FortranFloatField(10, 34, 2),
            FortranFloatField(10, 44, 2),
            FortranFloatField(10, 54, 2),
            FortranFloatField(10, 64, 2),
            FortranFloatField(10, 74, 2),
            FortranFloatField(10, 84, 2),
            FortranFloatField(10, 94, 2),
            FortranFloatField(10, 104, 2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição RE associada aos limites

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio inicial para consideração dos limites, até
        que sejam especificados novos limites.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[1] = e

    @property
    def limite_inferior(self) -> list[float] | None:
        """
        O limite inferior por patamar para a restrição elétrica

        :return: O limite
        :rtype: list[float] | None
        """
        return self.data[2::2]

    @limite_inferior.setter
    def limite_inferior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 2, 2)

    @property
    def limite_superior(self) -> list[float] | None:
        """
        O limite superior por patamar para a restrição elétrica

        :return: O limite
        :rtype: list[float] | None
        """
        return self.data[3::2]

    @limite_superior.setter
    def limite_superior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 3, 2)


class FU(Register):
    """
    Registro que contém os coeficientes das usinas hidráulicas
    nas restrições elétricas.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FU  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4, preferred_size=3),
            FortranIntegerField(2, 9),
            FortranIntegerField(3, 14),
            FortranFloatField(10, 19, 7),
            FortranIntegerField(2, 30),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição elétrica, segundo registro RE.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado.

        :return: O estágio como `int`.
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[1] = c

    @property
    def codigo_usina(self) -> int | None:
        """
        O número da UHE conforme registro UH.

        :return: O número da UHE como `int`.
        """
        return self.data[2]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[2] = c

    @property
    def coeficiente(self) -> float | None:
        """
        O coeficiente de participação da usina na restrição.

        :return: O coeficiente como `float`
        """
        return self.data[3]

    @coeficiente.setter
    def coeficiente(self, f: float) -> None:
        self.data[3] = f

    @property
    def frequencia(self) -> int | None:
        """
        A frequência para restrição elétrica, valendo 50 ou 60
        para Itaipu e 0 para as demais.

        :return: O número da frequencia como `int`.
        """
        return self.data[4]

    @frequencia.setter
    def frequencia(self, c: int) -> None:
        self.data[4] = c


class FT(Register):
    """
    Registro que contém os coeficientes das usinas térmicas
    nas restrições elétricas.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FT  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4, preferred_size=3),
            FortranIntegerField(2, 9),
            FortranIntegerField(3, 14),
            FortranIntegerField(2, 19),
            FortranFloatField(10, 24, 7),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição elétrica, segundo registro RE.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado.

        :return: O estágio como `int`.
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[1] = c

    @property
    def codigo_usina(self) -> int | None:
        """
        O número da UTE conforme registro CT.

        :return: O número da UTE como `int`.
        """
        return self.data[2]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[2] = c

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado conforme registros CT ou TG.

        :return: O código do submercado como `int`.
        """
        return self.data[3]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[3] = s

    @property
    def coeficiente(self) -> float | None:
        """
        O coeficiente de participação da usina na restrição.

        :return: O coeficiente como `float`
        """
        return self.data[4]

    @coeficiente.setter
    def coeficiente(self, f: float) -> None:
        self.data[4] = f


class FI(Register):
    """
    Registro que contém o sentido do fluxo da interligação
    entre os subsistemas associados à restrição elétrica.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FI  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4, preferred_size=3),
            FortranIntegerField(2, 9),
            LiteralField(2, 14),
            LiteralField(2, 19),
            FortranFloatField(10, 24, 7),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição elétrica, segundo registro RE.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado.

        :return: O estágio como `int`.
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[1] = c

    @property
    def codigo_submercado_de(self) -> str | None:
        """
        O submercado de origem conforme registros SB.

        :return: O submercado como `str`.
        """
        return self.data[2]

    @codigo_submercado_de.setter
    def codigo_submercado_de(self, s: str) -> None:
        self.data[2] = s

    @property
    def codigo_submercado_para(self) -> str | None:
        """
        O submercado de destino conforme registros SB.

        :return: O  submercado como `str`.
        """
        return self.data[3]

    @codigo_submercado_para.setter
    def codigo_submercado_para(self, s: str) -> None:
        self.data[3] = s

    @property
    def coeficiente(self) -> float | None:
        """
        O coeficiente de participação da interligação.

        :return: O coeficiente como `float`
        """
        return self.data[4]

    @coeficiente.setter
    def coeficiente(self, f: float) -> None:
        self.data[4] = f


class FE(Register):
    """
    Registro que contém os coeficientes dos contratos de importação
    e exportação nas restrições elétricas.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4, preferred_size=3),
            FortranIntegerField(2, 9),
            FortranIntegerField(3, 14),
            FortranIntegerField(2, 19),
            FortranFloatField(10, 24, 7),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição elétrica, segundo registro RE.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado.

        :return: O estágio como `int`.
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[1] = c

    @property
    def numero_contrato(self) -> int | None:
        """
        O número do contrato de importação ou exportação conforme
        registros CI ou CE.

        :return: O número do contrato como `int`.
        """
        return self.data[2]

    @numero_contrato.setter
    def numero_contrato(self, c: int) -> None:
        self.data[2] = c

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado conforme registro SB.

        :return: O código do submercado como `int`.
        """
        return self.data[3]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[3] = s

    @property
    def coeficiente(self) -> float | None:
        """
        O coeficiente de participação do contrato na restrição.

        :return: O coeficiente como `float`
        """
        return self.data[4]

    @coeficiente.setter
    def coeficiente(self, f: float) -> None:
        self.data[4] = f


class VI(Register):
    """
    Registro que contém os tempos de viagem da água entre usinas.
    """

    __slots__: list[str] = []

    IDENTIFIER = "VI  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(3, 9),
            FortranFloatField(5, 14, 3),
            FortranFloatField(5, 19, 3),
            FortranFloatField(5, 24, 3),
            FortranFloatField(5, 29, 3),
            FortranFloatField(5, 34, 3),
            FortranFloatField(5, 39, 3),
            FortranFloatField(5, 44, 3),
            FortranFloatField(5, 49, 3),
            FortranFloatField(5, 54, 3),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE a partir do qual é contabilizado
        o tempo de viagem.

        :return: O código
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def duracao(self) -> int | None:
        """
        A duração da viagem da água (em horas) entre a UHE do
        código informado e sua usina à jusante segundo o hidr.

        :return: A duração
        :rtype: int | None
        """
        return self.data[1]

    @duracao.setter
    def duracao(self, d: int) -> None:
        self.data[1] = d

    @property
    def vazao(self) -> list[float | None] | None:
        """
        As vazões defluentes das semanas passadas para a usina
        do código informado. A posição da vazão na lista indica
        a qual semana passada se refere [s-1, s-2, s-3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: As vazões
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[2::])

    @vazao.setter
    def vazao(self, v: list[float | None]) -> None:
        self.__atualiza_dados_lista(v, 2, 1)


class IR(Register):
    """
    Registro que contém as configurações de
    geração de relatórios de saída.
    """

    __slots__: list[str] = []

    IDENTIFIER = "IR  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(7, 4),
            FortranIntegerField(2, 14),
            FortranIntegerField(2, 19),
            FortranIntegerField(5, 24),
        ]
    )

    @property
    def tipo(self) -> str | None:
        """
        Mnemônico que contém o tipo de relatório de
        saída escolhido.

        :return: O mnemônico.
        :rtype: str | None
        """
        return self.data[0]

    @tipo.setter
    def tipo(self, t: str) -> None:
        self.data[0] = t


class CI(Register):
    """
    Registro que define contratos de importação de energia.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CI  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 8),
            LiteralField(10, 11),
            FortranIntegerField(2, 24),
            FortranFloatField(5, 29, 3),
            FortranFloatField(5, 34, 3),
            FortranFloatField(10, 39, 2, implied_decimals=2),
            FortranFloatField(5, 49, 3),
            FortranFloatField(5, 54, 3),
            FortranFloatField(10, 59, 2, implied_decimals=2),
            FortranFloatField(5, 69, 3),
            FortranFloatField(5, 74, 3),
            FortranFloatField(10, 79, 2, implied_decimals=2),
            FortranFloatField(5, 89, 3),
            FortranFloatField(5, 94, 3),
            FortranFloatField(10, 99, 2, implied_decimals=2),
            FortranFloatField(5, 109, 3),
            FortranFloatField(5, 114, 3),
            FortranFloatField(10, 119, 2, implied_decimals=2),
            FortranFloatField(5, 129, 3),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        # Atualiza apenas os 3 patamares de carga, preservando o fator de
        # perdas (campo 15), armazenado logo após o custo do último patamar.
        valores = (list(novos_dados) + [None] * 3)[:3]
        fim = indice_inicial + espacamento * 3
        self.data[indice_inicial:fim:espacamento] = valores

    @property
    def numero_contrato(self) -> int | None:
        """
        O número do contrato de importação.

        :return: O número.
        :rtype: int | None
        """
        return self.data[0]

    @numero_contrato.setter
    def numero_contrato(self, n: int) -> None:
        self.data[0] = n

    @property
    def codigo_submercado(self) -> int | None:
        """
        O índice do submercado ao qual pertence o contrato.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[1] = s

    @property
    def nome_contrato(self) -> str | None:
        """
        O nome do contrato de importação.

        :return: O nome como uma `str`.
        :rtype: str | None
        """
        return self.data[2]

    @nome_contrato.setter
    def nome_contrato(self, n: str) -> None:
        self.data[2] = n

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado às propriedades cadastradas.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[3]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[3] = e

    @property
    def limite_inferior(self) -> list[float] | None:
        """
        O limite inferior de importação de energia por patamar,
        em MWmed.

        :return: O limite inferior.
        :rtype: list[float] | None
        """
        return self.data[4:13:3]

    @limite_inferior.setter
    def limite_inferior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 4, 3)

    @property
    def limite_superior(self) -> list[float] | None:
        """
        O limite superior de importação de energia por patamar,
        em MWmed.

        :return: O limite superior.
        :rtype: list[float] | None
        """
        return self.data[5:13:3]

    @limite_superior.setter
    def limite_superior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 5, 3)

    @property
    def custo(self) -> list[float] | None:
        """
        O custo da energia importada por patamar, em $/MWh.

        :return: O custo.
        :rtype: list[float] | None
        """
        return self.data[6:13:3]

    @custo.setter
    def custo(self, c: list[float]) -> None:
        self.__atualiza_dados_lista(c, 6, 3)

    @property
    def fator_perdas(self) -> float | None:
        """
        O fator de perdas para o centro de gravidade da carga,
        em %.

        :return: O fator de perdas.
        :rtype: float | None
        """
        return self.data[13]

    @fator_perdas.setter
    def fator_perdas(self, f: float) -> None:
        self.data[13] = f


class CE(Register):
    """
    Registro que define contratos de exportação de energia.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 8),
            LiteralField(10, 11),
            FortranIntegerField(2, 24),
            FortranFloatField(5, 29, 3),
            FortranFloatField(5, 34, 3),
            FortranFloatField(10, 39, 2, implied_decimals=2),
            FortranFloatField(5, 49, 3),
            FortranFloatField(5, 54, 3),
            FortranFloatField(10, 59, 2, implied_decimals=2),
            FortranFloatField(5, 69, 3),
            FortranFloatField(5, 74, 3),
            FortranFloatField(10, 79, 2, implied_decimals=2),
            FortranFloatField(5, 89, 3),
            FortranFloatField(5, 94, 3),
            FortranFloatField(10, 99, 2, implied_decimals=2),
            FortranFloatField(5, 109, 3),
            FortranFloatField(5, 114, 3),
            FortranFloatField(10, 119, 2, implied_decimals=2),
            FortranFloatField(5, 129, 3),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        # Atualiza apenas os 3 patamares de carga, preservando o fator de
        # perdas (campo 15), armazenado logo após o custo do último patamar.
        valores = (list(novos_dados) + [None] * 3)[:3]
        fim = indice_inicial + espacamento * 3
        self.data[indice_inicial:fim:espacamento] = valores

    @property
    def numero_contrato(self) -> int | None:
        """
        O número do contrato de exportação.

        :return: O número.
        :rtype: int | None
        """
        return self.data[0]

    @numero_contrato.setter
    def numero_contrato(self, n: int) -> None:
        self.data[0] = n

    @property
    def codigo_submercado(self) -> int | None:
        """
        O índice do submercado ao qual pertence o contrato.

        :return: O submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[1] = s

    @property
    def nome_contrato(self) -> str | None:
        """
        O nome do contrato de exportação.

        :return: O nome como uma `str`.
        :rtype: str | None
        """
        return self.data[2]

    @nome_contrato.setter
    def nome_contrato(self, n: str) -> None:
        self.data[2] = n

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado às propriedades cadastradas.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[3]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[3] = e

    @property
    def limite_inferior(self) -> list[float] | None:
        """
        O limite inferior de exportação de energia por patamar,
        em MWmed.

        :return: O limite inferior.
        :rtype: list[float] | None
        """
        return self.data[4:13:3]

    @limite_inferior.setter
    def limite_inferior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 4, 3)

    @property
    def limite_superior(self) -> list[float] | None:
        """
        O limite superior de exportação de energia por patamar,
        em MWmed.

        :return: O limite superior.
        :rtype: list[float] | None
        """
        return self.data[5:13:3]

    @limite_superior.setter
    def limite_superior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 5, 3)

    @property
    def custo(self) -> list[float] | None:
        """
        O custo da energia exportada por patamar, em $/MWh.

        :return: O custo.
        :rtype: list[float] | None
        """
        return self.data[6:13:3]

    @custo.setter
    def custo(self, c: list[float]) -> None:
        self.__atualiza_dados_lista(c, 6, 3)

    @property
    def fator_perdas(self) -> float | None:
        """
        O fator de perdas para o centro de gravidade da carga,
        em %.

        :return: O fator de perdas.
        :rtype: float | None
        """
        return self.data[13]

    @fator_perdas.setter
    def fator_perdas(self, f: float) -> None:
        self.data[13] = f


class FC(Register):
    """
    Registro que contém informações para acessar a FCF fornecida
    pelo NEWAVE.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FC  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(6, 4),
            LiteralField(200, 14),
        ]
    )

    @property
    def tipo(self) -> str | None:
        """
        O tipo de arquivo da FCF na forma dos mnemônicos
        aceitos pelo DECOMP.

        :return: O mnemônico.
        :rtype: str | None
        """
        return self.data[0]

    @property
    def caminho(self) -> str | None:
        """
        O caminho relativo ou completo para o arquivo da
        FCF.

        :return: O caminho.
        :rtype: str | None
        """
        return self.data[1]

    @caminho.setter
    def caminho(self, c: str) -> None:
        self.data[1] = c


class EA(Register):
    """
    Registro que a ENA dos meses que antecedem o estudo.
    """

    __slots__: list[str] = []

    IDENTIFIER = "EA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            FortranFloatField(10, 9, 2),
            FortranFloatField(10, 19, 2),
            FortranFloatField(10, 29, 2),
            FortranFloatField(10, 39, 2),
            FortranFloatField(10, 49, 2),
            FortranFloatField(10, 59, 2),
            FortranFloatField(10, 69, 2),
            FortranFloatField(10, 79, 2),
            FortranFloatField(10, 89, 2),
            FortranFloatField(10, 99, 2),
            FortranFloatField(10, 109, 2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_ree(self) -> int | None:
        """
        O código do REE

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_ree.setter
    def codigo_ree(self, c: int) -> None:
        self.data[0] = c

    @property
    def ena(self) -> list[float | None] | None:
        """
        A ENA passada para o REE.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: O ena.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[1::])

    @ena.setter
    def ena(self, c: list[float | None]) -> None:
        self.__atualiza_dados_lista(c, 1, 1)
        self.data[1:] = c


class ES(Register):
    """
    Registro que define a ENA das semanas que antecedem o estudo.
    """

    __slots__: list[str] = []

    IDENTIFIER = "ES  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            FortranIntegerField(1, 9),
            FortranFloatField(10, 14, 2),
            FortranFloatField(10, 24, 2),
            FortranFloatField(10, 34, 2),
            FortranFloatField(10, 44, 2),
            FortranFloatField(10, 54, 2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_ree(self) -> int | None:
        """
        O código do REE

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_ree.setter
    def codigo_ree(self, c: int) -> None:
        self.data[0] = c

    @property
    def numero_semanas_mes_anterior(self) -> int | None:
        """
        O número de semanas do mês anterior

        :return: O número de semanas.
        :rtype: int | None
        """
        return self.data[1]

    @numero_semanas_mes_anterior.setter
    def numero_semanas_mes_anterior(self, c: int) -> None:
        self.data[1] = c

    @property
    def ena(self) -> list[float | None] | None:
        """
        A ENA passada para o REE.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: O ena.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[2::])

    @ena.setter
    def ena(self, c: list[float | None]) -> None:
        self.__atualiza_dados_lista(c, 1, 1)
        self.data[2:] = c


class QI(Register):
    """
    Registro que define o tempo de viagem para o cálculo da ENA.
    """

    __slots__: list[str] = []

    IDENTIFIER = "QI  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(5, 9, 1),
            FortranFloatField(5, 14, 1),
            FortranFloatField(5, 19, 1),
            FortranFloatField(5, 24, 1),
            FortranFloatField(5, 29, 1),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE.

        :return: O índice.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def vazao(self) -> list[float | None] | None:
        """
        As vazões incrementais para cálculo da ENA.

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: As incrementais para cálculo da ENA.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[1::])

    @vazao.setter
    def vazao(self, c: list[float | None]) -> None:
        self.__atualiza_dados_lista(c, 1, 1)
        self.data[1:] = c


class RT(Register):
    """
    Registro utilizado para retirada de restrições de soleira de
    vertedouro e de canais de desvio.
    """

    __slots__: list[str] = []

    IDENTIFIER = "RT  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(6, 4),
        ]
    )

    @property
    def restricao(self) -> str | None:
        """
        O mnemônico da restrição removida.

        :return: O mnemônico
        :rtype: str | None
        """
        return self.data[0]

    @restricao.setter
    def restricao(self, m: str) -> None:
        self.data[0] = m


class TI(Register):
    """
    Registro que contém as taxas de irrigação por UHE.
    """

    IDENTIFIER = "TI  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(5, 9, 2),
            FortranFloatField(5, 14, 2),
            FortranFloatField(5, 19, 2),
            FortranFloatField(5, 24, 2),
            FortranFloatField(5, 29, 2),
            FortranFloatField(5, 34, 2),
            FortranFloatField(5, 39, 2),
            FortranFloatField(5, 44, 2),
            FortranFloatField(5, 49, 2),
            FortranFloatField(5, 54, 2),
            FortranFloatField(5, 59, 2),
            FortranFloatField(5, 64, 2),
            FortranFloatField(5, 69, 2),
            FortranFloatField(5, 74, 2),
            FortranFloatField(5, 79, 2),
            FortranFloatField(5, 84, 2),
            FortranFloatField(5, 89, 2),
            FortranFloatField(5, 94, 2),
            FortranFloatField(5, 99, 2),
            FortranFloatField(5, 104, 2),
            FortranFloatField(5, 109, 2),
            FortranFloatField(5, 114, 2),
            FortranFloatField(5, 119, 2),
            FortranFloatField(5, 124, 2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE associada às taxas de irrigação

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def taxa(self) -> list[float | None] | None:
        """
        As taxas de irrigação por estágio do estudo. A
        posição da taxa na lista indica a qual estágio
        ela está associada [e1, e2, e3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: As taxas.
        :type: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[1::])

    @taxa.setter
    def taxa(self, tx: list[float | None]) -> None:
        self.__atualiza_dados_lista(tx, 1, 1)


class DA(Register):
    """
    Registro que contém as retiradas de água para outros usos
    (desvios de água) por UHE.
    """

    __slots__: list[str] = []

    IDENTIFIER = "DA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(3, 9),
            FortranIntegerField(2, 13),
            FortranFloatField(6, 16, 2),
            FortranFloatField(4, 24, 1),
            FortranFloatField(10, 34, 2),
        ]
    )

    @property
    def codigo_usina_retirada(self) -> int | None:
        """
        O código da UHE a montante da qual será feita a retirada.

        :return: O código
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_retirada.setter
    def codigo_usina_retirada(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_usina_retorno(self) -> int | None:
        """
        O código da UHE a montante da qual se derá o retorno.

        :return: O código
        :rtype: int | None
        """
        return self.data[1]

    @codigo_usina_retorno.setter
    def codigo_usina_retorno(self, c: int) -> None:
        self.data[1] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado à restrição DA.

        :return: O estágio
        :rtype: int | None
        """
        return self.data[2]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[2] = c

    @property
    def vazao_desviada(self) -> float | None:
        """
        A vazão a ser desviada em m³/s.

        :return: A vazão
        :rtype: float | None
        """
        return self.data[3]

    @vazao_desviada.setter
    def vazao_desviada(self, c: float) -> None:
        self.data[3] = c

    @property
    def retorno_percentual(self) -> float | None:
        """
        O retorno em percentual da vazão desviada.

        :return: O retorno percentual
        :rtype: float | None
        """
        return self.data[4]

    @retorno_percentual.setter
    def retorno_percentual(self, c: float) -> None:
        self.data[4] = c

    @property
    def custo(self) -> float | None:
        """
        O custo de não antedimento do desvio em $/hm³.

        :return: O custo
        :rtype: float | None
        """
        return self.data[5]

    @custo.setter
    def custo(self, c: float) -> None:
        self.data[5] = c


class FP(Register):
    """
    Registro que contém os cadastros de restrições de alteração na
    função de produção das usinas.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FP  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(3, 9),
            FortranIntegerField(1, 14),
            FortranIntegerField(4, 16),
            FortranFloatField(5, 21, 3),
            FortranFloatField(5, 27, 3),
            FortranIntegerField(1, 34),
            FortranIntegerField(4, 36),
            FortranFloatField(5, 41, 3),
            FortranFloatField(5, 47, 3),
            FortranFloatField(5, 54, 3),
            FortranFloatField(5, 60, 3),
            FortranFloatField(3, 66, 3),
        ]
    )

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UHE associada à restrição FP.

        :return: O código
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado à restrição FP.

        :return: O estágio
        :rtype: int | None
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[1] = e

    @property
    def tipo_entrada_janela_turbinamento(self) -> int | None:
        """
        O tipo de entrada da janela de turbinamento fornecido
        na restrição FP. 0 para limites em percentual da vazão turbinada
        máxima das usinas, 1 para limites em m3/s.

        :return: O tipo de entrada
        :rtype: int | None
        """
        return self.data[2]

    @tipo_entrada_janela_turbinamento.setter
    def tipo_entrada_janela_turbinamento(self, t: int) -> None:
        self.data[2] = t

    @property
    def numero_pontos_turbinamento(self) -> int | None:
        """
        O número de pontos para discretização da janela de
        turbinamento. Máximo permitido de 1000 pontos.

        :return: O número de pontos
        :rtype: int | None
        """
        return self.data[3]

    @numero_pontos_turbinamento.setter
    def numero_pontos_turbinamento(self, n: int) -> None:
        self.data[3] = n

    @property
    def limite_inferior_janela_turbinamento(self) -> float | None:
        """
        O limite inferior da janela de turbinamento.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[4]

    @limite_inferior_janela_turbinamento.setter
    def limite_inferior_janela_turbinamento(self, lim: float) -> None:
        self.data[4] = lim

    @property
    def limite_superior_janela_turbinamento(self) -> float | None:
        """
        O limite superior da janela de turbinamento.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[5]

    @limite_superior_janela_turbinamento.setter
    def limite_superior_janela_turbinamento(self, lim: float) -> None:
        self.data[5] = lim

    @property
    def tipo_entrada_janela_volume(self) -> int | None:
        """
        O tipo de entrada da janela de volume fornecido
        na restrição FP. 0 para limites em percentual do volume útil
        das usinas, 1 para limites em hm3.

        :return: O tipo de entrada.
        :rtype: int | None
        """
        return self.data[6]

    @tipo_entrada_janela_volume.setter
    def tipo_entrada_janela_volume(self, t: int) -> None:
        self.data[6] = t

    @property
    def numero_pontos_volume(self) -> int | None:
        """
        O número de pontos para discretização da janela de
        volume. Máximo permitido de 1000 pontos.

        :return: O número de pontos.
        :rtype: int | None
        """
        return self.data[7]

    @numero_pontos_volume.setter
    def numero_pontos_volume(self, n: int) -> None:
        self.data[7] = n

    @property
    def limite_inferior_janela_volume(self) -> float | None:
        """
        A redução aplicada ao volume útil da usina, para ser utilizado
        como limite inferior da janela de volume.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[8]

    @limite_inferior_janela_volume.setter
    def limite_inferior_janela_volume(self, lim: float) -> None:
        self.data[8] = lim

    @property
    def limite_superior_janela_volume(self) -> float | None:
        """
        O acréscimo aplicado ao volume útil da usina, para ser utilizado
        como limite superior da janela de volume.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[9]

    @limite_superior_janela_volume.setter
    def limite_superior_janela_volume(self, lim: float) -> None:
        self.data[9] = lim


class RQ(Register):
    """
    Registro que contém os percentuais de vazão defluente
    mínima histórica para cada REE.
    """

    __slots__: list[str] = []

    IDENTIFIER = "RQ  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            FortranFloatField(5, 9, 2),
            FortranFloatField(5, 14, 2),
            FortranFloatField(5, 19, 2),
            FortranFloatField(5, 24, 2),
            FortranFloatField(5, 29, 2),
            FortranFloatField(5, 34, 2),
            FortranFloatField(5, 39, 2),
            FortranFloatField(5, 44, 2),
            FortranFloatField(5, 49, 2),
            FortranFloatField(5, 54, 2),
            FortranFloatField(5, 59, 2),
            FortranFloatField(5, 64, 2),
            FortranFloatField(5, 69, 2),
            FortranFloatField(5, 74, 2),
            FortranFloatField(5, 79, 2),
            FortranFloatField(5, 84, 2),
            FortranFloatField(5, 89, 2),
            FortranFloatField(5, 94, 2),
            FortranFloatField(5, 99, 2),
            FortranFloatField(5, 104, 2),
            FortranFloatField(5, 109, 2),
            FortranFloatField(5, 114, 2),
            FortranFloatField(5, 119, 2),
            FortranFloatField(5, 124, 2),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_ree(self) -> int | None:
        """
        O código do REE associado às vazões mínimas.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_ree.setter
    def codigo_ree(self, r: int) -> None:
        self.data[0] = r

    @property
    def vazao(self) -> list[float | None] | None:
        """
        As vazões defluentes mínimas (percentuais)
        para o REE, por estágio [e1, e2, e3, ...].

        Um campo em branco antes do último valor é None na sua posição, e os
        brancos ao final não entram na lista.

        :return: A vazão.
        :rtype: list[float | None] | None
        """
        return _ate_ultimo_valor(self.data[1:])

    @vazao.setter
    def vazao(self, v: list[float | None]) -> None:
        self.__atualiza_dados_lista(v, 1, 1)
        self.data[1:] = v


class EZ(Register):
    """
    Registro que contém o percentual do volume útil das usinas
    de subsistemas acoplados hidraulicamente considerado no
    cálculo da energia armazenada.
    """

    __slots__: list[str] = []

    IDENTIFIER = "EZ  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(5, 9, 2),
        ]
    )

    @property
    def codigo_usina(self) -> int | None:
        """
        Código da UHE associada, conforme registro UH.

        :return: O código da UHE.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def volume(self) -> float | None:
        """
        O percentual do volume útil considerado para cálculo.

        :return: O percentual do volume útil (%).
        :rtype: float | None
        """
        return self.data[1]

    @volume.setter
    def volume(self, u: float) -> None:
        self.data[1] = u


class HV(Register):
    """
    Registro que contém os cadastros de restrições de volume armazenado.
    """

    __slots__: list[str] = []

    IDENTIFIER = "HV  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(2, 14),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição HV.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio_inicial(self) -> int | None:
        """
        O estágio inicial de consideração da restrição HV.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio_inicial.setter
    def estagio_inicial(self, e: int) -> None:
        self.data[1] = e

    @property
    def estagio_final(self) -> int | None:
        """
        O estágio final de consideração da restrição HV.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[2]

    @estagio_final.setter
    def estagio_final(self, e: int) -> None:
        self.data[2] = e


class LV(Register):
    """
    Registro que contém os cadastros dos limites das
    restrições de volume armazenado.
    """

    __slots__: list[str] = []

    IDENTIFIER = "LV  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranFloatField(10, 14, 2),
            FortranFloatField(10, 24, 2),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição HV associada aos limites

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """'
        O estágio de consideração dos limites.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[1] = e

    @property
    def limite_inferior(self) -> float | None:
        """
        O limite inferior para o armazenamento.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[2]

    @limite_inferior.setter
    def limite_inferior(self, lim: float) -> None:
        self.data[2] = lim

    @property
    def limite_superior(self) -> float | None:
        """
        O limite superior para o armazenamento.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[3]

    @limite_superior.setter
    def limite_superior(self, lim: float) -> None:
        self.data[3] = lim


class CV(Register):
    """
    Registro que contém os coeficientes das usinas hidráulicas
    nas restrições de volume armazenado.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CV  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(3, 14),
            FortranFloatField(10, 19, 7),
            LiteralField(4, 34),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição de volume, segundo registro HV.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado.

        :return: O estágio como `int`.
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[1] = c

    @property
    def codigo_usina(self) -> int | None:
        """
        O número da UHE ou estação de bombeamento conforme registros UH ou UE.

        :return: O número da UHE como `int`.
        """
        return self.data[2]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[2] = c

    @property
    def coeficiente(self) -> float | None:
        """
        O coeficiente da variável na restrição.

        :return: O coeficiente como `float`
        """
        return self.data[3]

    @coeficiente.setter
    def coeficiente(self, f: float) -> None:
        self.data[3] = f

    @property
    def tipo(self) -> str | None:
        """
        O mnemônico de tipo da restrição.

        :return: O tipo como `str`.
        """
        return self.data[4]

    @tipo.setter
    def tipo(self, t: str) -> None:
        self.data[4] = t


class HQ(Register):
    """
    Registro que contém os cadastros de restrições de vazões.
    """

    __slots__: list[str] = []

    IDENTIFIER = "HQ  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(2, 14),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição HQ.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio_inicial(self) -> int | None:
        """
        O estágio inicial de consideração da restrição HQ.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio_inicial.setter
    def estagio_inicial(self, e: int) -> None:
        self.data[1] = e

    @property
    def estagio_final(self) -> int | None:
        """
        O estágio final de consideração da restrição HQ.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[2]

    @estagio_final.setter
    def estagio_final(self, e: int) -> None:
        self.data[2] = e


class LQ(Register):
    """
    Registro que contém os cadastros dos limites das
    restrições de vazão.
    """

    __slots__: list[str] = []

    IDENTIFIER = "LQ  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranFloatField(10, 14, 2),
            FortranFloatField(10, 24, 2),
            FortranFloatField(10, 34, 2),
            FortranFloatField(10, 44, 2),
            FortranFloatField(10, 54, 2),
            FortranFloatField(10, 64, 2),
            FortranFloatField(10, 74, 1),
            FortranFloatField(10, 84, 1),
            FortranFloatField(10, 94, 1),
            FortranFloatField(10, 104, 1),
        ]
    )

    def __atualiza_dados_lista(
        self,
        novos_dados: list[Any],
        indice_inicial: int,
        espacamento: int,
    ) -> None:
        atuais = len(self.data)
        ultimo_indice = indice_inicial + espacamento * len(novos_dados)
        diferenca = (ultimo_indice - atuais) // espacamento
        if diferenca > 0:
            self.data += [None] * (ultimo_indice - atuais)
            diferenca -= 1
        novos_dados += [None] * abs(diferenca)
        self.data[indice_inicial::espacamento] = novos_dados

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição HQ associada aos limites

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio de consideração dos limites.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[1] = e

    @property
    def limite_inferior(self) -> list[float] | None:
        """
        O limite inferior por patamar para a vazão.

        :return: Os limites.
        :rtype: list[float] | None
        """
        return self.data[2::2]

    @limite_inferior.setter
    def limite_inferior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 2, 2)

    @property
    def limite_superior(self) -> list[float] | None:
        """
        O limite superior por patamar para a vazão.

        :return: Os limites.
        :rtype: list[float] | None
        """
        return self.data[3::2]

    @limite_superior.setter
    def limite_superior(self, lim: list[float]) -> None:
        self.__atualiza_dados_lista(lim, 3, 2)


class CQ(Register):
    """
    Registro que contém os coeficientes das usinas hidráulicas
    nas restrições de vazão.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CQ  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(3, 14),
            FortranFloatField(10, 19, 7),
            LiteralField(4, 34),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição de vazão, segundo registro HQ.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado.

        :return: O estágio como `int`.
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[1] = c

    @property
    def codigo_usina(self) -> int | None:
        """
        O número da UHE conforme registro UH.

        :return: O número da UHE como `int`.
        """
        return self.data[2]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[2] = c

    @property
    def coeficiente(self) -> float | None:
        """
        O coeficiente da variável na restrição.

        :return: O coeficiente como `float`
        """
        return self.data[3]

    @coeficiente.setter
    def coeficiente(self, f: float) -> None:
        self.data[3] = f

    @property
    def tipo(self) -> str | None:
        """
        O mnemônico de tipo da restrição.

        :return: O tipo como `str`.
        """
        return self.data[4]

    @tipo.setter
    def tipo(self, t: str) -> None:
        self.data[4] = t


class HA(Register):
    """
    Registro que contém os cadastros de restrições de afluência.
    """

    __slots__: list[str] = []

    IDENTIFIER = "HA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(2, 14),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição HA.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio_inicial(self) -> int | None:
        """
        O estágio inicial de consideração da restrição HA.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio_inicial.setter
    def estagio_inicial(self, e: int) -> None:
        self.data[1] = e

    @property
    def estagio_final(self) -> int | None:
        """
        O estágio final de consideração da restrição HA.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[2]

    @estagio_final.setter
    def estagio_final(self, e: int) -> None:
        self.data[2] = e


class LA(Register):
    """
    Registro que contém os cadastros dos limites das
    restrições de afluência.
    """

    __slots__: list[str] = []

    IDENTIFIER = "LA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranFloatField(10, 14, 2),
            FortranFloatField(10, 24, 2),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição HA associada aos limites

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio de consideração dos limites.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[1] = e

    @property
    def limite_inferior(self) -> float | None:
        """
        O limite inferior para a afluência.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[2]

    @limite_inferior.setter
    def limite_inferior(self, lim: float) -> None:
        self.data[2] = lim

    @property
    def limite_superior(self) -> float | None:
        """
        O limite superior para a afluência.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[3]

    @limite_superior.setter
    def limite_superior(self, lim: float) -> None:
        self.data[3] = lim


class CA(Register):
    """
    Registro que contém as usinas hidráulicas
    nas restrições de afluência.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(2, 9),
            FortranIntegerField(3, 14),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código da restrição de afluência, segundo registro HA.

        :return: O código como `int`.
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def estagio(self) -> int | None:
        """
        O estágio associado.

        :return: O estágio como `int`.
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, c: int) -> None:
        self.data[1] = c

    @property
    def codigo_usina(self) -> int | None:
        """
        O número da UHE conforme registro UH.

        :return: O número da UHE como `int`.
        """
        return self.data[2]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[2] = c


class AR(Register):
    """
    Registro que contém as configurações de aversão a risco.
    """

    __slots__: list[str] = []

    IDENTIFIER = "AR  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 5),
            FortranFloatField(5, 11, 3),
            FortranFloatField(5, 17, 3),
        ]
    )

    @property
    def estagio(self) -> int | None:
        """
        O estágio inicial de aplicação do CVaR.

        :return: O índice do estágio inicial.
        :rtype: int | None
        """
        return self.data[0]

    @estagio.setter
    def estagio(self, p: int) -> None:
        self.data[0] = p

    @property
    def lamb(self) -> float | None:
        """
        O valor de lambda utilizado no CVaR.

        :return: O valor de lambda
        :rtype: float | None
        """
        return self.data[1]

    @lamb.setter
    def lamb(self, v: float) -> None:
        self.data[1] = v

    @property
    def alfa(self) -> float | None:
        """
        O valor de alfa utilizado no CVaR.

        :return: O valor de alfa
        :rtype: float | None
        """
        return self.data[2]

    @alfa.setter
    def alfa(self, v: float) -> None:
        self.data[2] = v


class EV(Register):
    """
    Registro que contém as configurações de consideração
    da evaporação.
    """

    __slots__: list[str] = []

    IDENTIFIER = "EV  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(1, 4),
            LiteralField(3, 9),
        ]
    )

    @property
    def modelo(self) -> int | None:
        """
        O modelo de evaporação considerado

        :return: O modelo.
        :rtype: int | None
        """
        return self.data[0]

    @modelo.setter
    def modelo(self, m: int) -> None:
        self.data[0] = m

    @property
    def volume_referencia(self) -> str | None:
        """
        O mnemônico para o volume considerado

        :return: O mnemônico.
        :rtype: str | None
        """
        return self.data[1]

    @volume_referencia.setter
    def volume_referencia(self, v: str) -> None:
        self.data[1] = v


class FJ(Register):
    """
    Registro que contém o arquivo de polinômios de jusante.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FJ  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(12, 4),
        ]
    )

    @property
    def arquivo(self) -> str:
        """
        O nome do arquivo.

        :return: O nome
        :rtype: str | None
        """
        return self.data[0]

    @arquivo.setter
    def arquivo(self, a: str) -> None:
        self.data[0] = a


class HE(Register):
    """
    Registro que contém o cadastro de uma restrição de energia
    armazenada.
    """

    __slots__: list[str] = []

    IDENTIFIER = "HE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(1, 9),
            FortranFloatField(10, 14, 2),
            FortranIntegerField(2, 25),
            FortranFloatField(10, 28, 2),
            FortranIntegerField(1, 39),
            FortranIntegerField(1, 41),
            FortranIntegerField(1, 43),
            LiteralField(60, 45),
            FortranIntegerField(1, 106),
        ]
    )

    @property
    def codigo_restricao(self) -> int | None:
        """
        O código de cadastro da restrição HE

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def tipo_limite(self) -> int | None:
        """
        O tipo de limite especificado na restrição HE,
        em valor absoluto ou percentual.

        :return: O tipo.
        :rtype: int | None
        """
        return self.data[1]

    @tipo_limite.setter
    def tipo_limite(self, t: int) -> None:
        self.data[1] = t

    @property
    def limite(self) -> float | None:
        """
        O limite para a energia armazenada associada
        ao registro HE.

        :return: O limite.
        :rtype: float | None
        """
        return self.data[2]

    @limite.setter
    def limite(self, lim: float) -> None:
        self.data[2] = lim

    @property
    def estagio(self) -> int | None:
        """
        O estágio para consideração da restrição.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[3]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[3] = e

    @property
    def valor_penalidade(self) -> float | None:
        """
        O valor da penalidade para a violação da restrição.

        :return: O valor.
        :rtype: float | None
        """
        return self.data[4]

    @valor_penalidade.setter
    def valor_penalidade(self, p: float) -> None:
        self.data[4] = p

    @property
    def forma_calculo_produtibilidades(self) -> int | None:
        """
        Flag para indicar a forma de cálculo das produtividades
        das usinas usadas nas restrição.

        :return: A flag.
        :rtype: int | None
        """
        return self.data[5]

    @forma_calculo_produtibilidades.setter
    def forma_calculo_produtibilidades(self, t: int) -> None:
        self.data[5] = t

    @property
    def tipo_valores_produtibilidades(self) -> int | None:
        """
        Flag para indicar o tipo dos valores das produtividades
        das usinas usadas nas restrição.

        :return: O tipo.
        :rtype: int | None
        """
        return self.data[6]

    @tipo_valores_produtibilidades.setter
    def tipo_valores_produtibilidades(self, t: int) -> None:
        self.data[6] = t

    @property
    def tipo_penalidade(self) -> int | None:
        """
        O tipo de penalidade a ser considerada ao violar a
        restrição (inviabilidade ou penalização).

        :return: O tipo.
        :rtype: int | None
        """
        return self.data[7]

    @tipo_penalidade.setter
    def tipo_penalidade(self, t: int) -> None:
        self.data[7] = t

    @property
    def arquivo_produtibilidades(self) -> str | None:
        """
        O arquivo com as definições das produtibilidades usadas
        para o cálculo da restrição RHE.

        :return: O arquivo externo com as produbitibilidades.
        :rtype: str | None
        """
        return self.data[8]

    @arquivo_produtibilidades.setter
    def arquivo_produtibilidades(self, t: str) -> None:
        self.data[8] = t

    @property
    def tolerancia_simulacao_final(self) -> int | None:
        """
        Flag para indicar se é considerada a tolerância de 0,01 MWmes
        na verificação do atendimento à restrição RHE na simulação
        final.

        :return: A flag.
        :rtype: int | None
        """
        return self.data[9]

    @tolerancia_simulacao_final.setter
    def tolerancia_simulacao_final(self, t: int) -> None:
        self.data[9] = t


class CM(Register):
    """
    Registro que contém os coeficientes de uma restrição RHE.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CM  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(3, 9),
            FortranFloatField(10, 14, 2),
        ]
    )

    @property
    def codigo_restricao(self) -> int:
        """
        O código de cadastro da restrição CM

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_ree(self) -> int:
        """
        O REE do coeficiente

        :return: O REE.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_ree.setter
    def codigo_ree(self, e: int) -> None:
        self.data[1] = e

    @property
    def coeficiente(self) -> float:
        """
        O coeficiente de energia considerado

        :return: O coeficiente.
        :rtype: float | None
        """
        return self.data[2]

    @coeficiente.setter
    def coeficiente(self, c: float) -> None:
        self.data[2] = c


class PD(Register):
    """
    Registro que contém a escolha do algoritmo para
    resolução do PL.
    """

    __slots__: list[str] = []

    IDENTIFIER = "PD  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(6, 4),
        ]
    )

    @property
    def algoritmo(self) -> str | None:
        """
        O algoritmo considerado.

        :return: O identificador do algoritmo.
        :rtype: str | None
        """
        return self.data[0]

    @algoritmo.setter
    def algoritmo(self, m: str) -> None:
        self.data[0] = m


class PU(Register):
    """
    Registro que habilita a solução do problema
    via PL único.
    """

    __slots__: list[str] = []

    IDENTIFIER = "PU  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(1, 4),
        ]
    )

    @property
    def pl(self) -> int | None:
        """
        O tipo de pl considerado.

        :return: O identificador do pl.
        :rtype: int | None
        """
        return self.data[0]

    @pl.setter
    def pl(self, m: int) -> None:
        self.data[0] = m


class RC(Register):
    """
    Registro que inclui restrições do tipo escada.
    """

    __slots__: list[str] = []

    IDENTIFIER = "RC  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(6, 4),
        ]
    )

    @property
    def mnemonico(self) -> str | None:
        """
        O tipo de mnemonico considerado.

        :return: O identificador do mnemonico.
        :rtype: str | None
        """
        return self.data[0]

    @mnemonico.setter
    def mnemonico(self, m: str) -> None:
        self.data[0] = m


class PE(Register):
    """
    Registro que altera as penalidades de vertimento,
    intercâmbio e desvios.
    """

    __slots__: list[str] = []

    IDENTIFIER = "PE  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(2, 4),
            FortranIntegerField(1, 7),
            FortranFloatField(10, 9, 6),
        ]
    )

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado considerado

        :return: O código do submercado.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_submercado.setter
    def codigo_submercado(self, m: int) -> None:
        self.data[0] = m

    @property
    def tipo(self) -> int | None:
        """
        O tipo de penalidade a ser modificado

        :return: O indice do tipo de penalidade
        :rtype: int | None
        """
        return self.data[1]

    @tipo.setter
    def tipo(self, m: int) -> None:
        self.data[1] = m

    @property
    def penalidade(self) -> float | None:
        """
        O novo valor de penalidade

        :return: O valor da penalidade
        :rtype: float | None
        """
        return self.data[2]

    @penalidade.setter
    def penalidade(self, m: float) -> None:
        self.data[2] = m


class TS(Register):
    """
    Registro que altera as tolerâncias do solver.
    """

    __slots__: list[str] = []

    IDENTIFIER = "TS  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranFloatField(17, 4, 15, implied_decimals=15),
            FortranFloatField(17, 22, 15, implied_decimals=15),
            FortranIntegerField(1, 42),
            FortranFloatField(17, 46, 15, implied_decimals=15),
        ]
    )

    @property
    def tolerancia_primaria(self) -> float | None:
        """
        A nova tolerância primária do solver.

        :return: A tolerância
        :rtype: float | None
        """
        return self.data[0]

    @tolerancia_primaria.setter
    def tolerancia_primaria(self, m: float) -> None:
        self.data[0] = m

    @property
    def tolerancia_secundaria(self) -> float | None:
        """
        A nova tolerância secundária do solver.

        :return: A tolerância
        :rtype: float | None
        """
        return self.data[1]

    @tolerancia_secundaria.setter
    def tolerancia_secundaria(self, m: float) -> None:
        self.data[1] = m

    @property
    def zera_coeficientes(self) -> int | None:
        """
        Habilita ou não a funcionalidade de zerar coeficientes
        em casos de cortes não ótimos.

        :return: O valor do flag
        :rtype: int | None
        """
        return self.data[2]

    @zera_coeficientes.setter
    def zera_coeficientes(self, m: int) -> None:
        self.data[2] = m

    @property
    def tolerancia_teste_otimalidade(self) -> float | None:
        """
        A nova tolerância usada no teste de otimalidade da
        solução do PL.

        :return: A tolerância
        :rtype: float | None
        """
        return self.data[3]

    @tolerancia_teste_otimalidade.setter
    def tolerancia_teste_otimalidade(self, m: float) -> None:
        self.data[3] = m


class PV(Register):
    """
    Registro que altera as penalidades das variáveis de folga
    do problema e as tolerâncias para a viabilidade das restrições.
    """

    __slots__: list[str] = []

    IDENTIFIER = "PV  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranFloatField(20, 4, 5),
            FortranFloatField(20, 27, 5),
            FortranIntegerField(3, 50),
            FortranFloatField(3, 56, 1),
            FortranFloatField(20, 62, 5),
            FortranFloatField(20, 85, 5),
        ]
    )

    @property
    def penalidade_variaveis_folga(self) -> float | None:
        """
        A nova penalidade para as variáveis de folga (R$/MWh).

        :return: A tolerância
        :rtype: float | None
        """
        return self.data[0]

    @penalidade_variaveis_folga.setter
    def penalidade_variaveis_folga(self, m: float) -> None:
        self.data[0] = m

    @property
    def tolerancia_viabilidade_restricoes(self) -> float | None:
        """
        A nova tolerância para a viabilidade das restrições.

        :return: A tolerância
        :rtype: float | None
        """
        return self.data[1]

    @tolerancia_viabilidade_restricoes.setter
    def tolerancia_viabilidade_restricoes(self, m: float) -> None:
        self.data[1] = m

    @property
    def iteracoes_atualizacao_penalidade(self) -> int | None:
        """
        O número de iterações para atualização da penalidade variável
        iterativa para as folgas.

        :return: O número de iterações
        :rtype: int | None
        """
        return self.data[2]

    @iteracoes_atualizacao_penalidade.setter
    def iteracoes_atualizacao_penalidade(self, m: int) -> None:
        self.data[2] = m

    @property
    def fator_multiplicacao_folga(self) -> float | None:
        """
        O fator para multiplicação da folga ao longo das restrições.

        :return: A tolerância
        :rtype: float | None
        """
        return self.data[3]

    @fator_multiplicacao_folga.setter
    def fator_multiplicacao_folga(self, m: float) -> None:
        self.data[3] = m

    @property
    def valor_inicial_variaveis_folga(self) -> float | None:
        """
        O valor inicial ou mínimo para as variáveis de folga.

        :return: O valor mínimo
        :rtype: float | None
        """
        return self.data[4]

    @valor_inicial_variaveis_folga.setter
    def valor_inicial_variaveis_folga(self, m: float) -> None:
        self.data[4] = m

    @property
    def valor_final_variaveis_folga(self) -> float | None:
        """
        O valor final ou máximo para as variáveis de folga.

        :return: O valor máximo
        :rtype: float | None
        """
        return self.data[5]

    @valor_final_variaveis_folga.setter
    def valor_final_variaveis_folga(self, m: float) -> None:
        self.data[5] = m


class CX(Register):
    """
    Registro que mapeia o acoplamento de usinas que representam
    complexos no NEWAVE com o DECOMP.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CX  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4),
            FortranIntegerField(4, 9),
        ]
    )

    @property
    def codigo_newave(self) -> int | None:
        """
        O código da usina no NEWAVE

        :return: O código
        :rtype: int | None
        """
        return self.data[0]

    @codigo_newave.setter
    def codigo_newave(self, m: int) -> None:
        self.data[0] = m

    @property
    def codigo_decomp(self) -> int | None:
        """
        O código da usina no DECOMP

        :return: O código
        :rtype: int | None
        """
        return self.data[1]

    @codigo_decomp.setter
    def codigo_decomp(self, m: int) -> None:
        self.data[1] = m


class FA(Register):
    """
    Registro que indica o nome do arquivo índice CSV.
    """

    __slots__: list[str] = []

    IDENTIFIER = "FA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(50, 4),
        ]
    )

    @property
    def arquivo(self) -> str | None:
        """
        O nome do arquivo índice CSV.

        :return: O nome do arquivo
        :rtype: str | None
        """
        return self.data[0]

    @arquivo.setter
    def arquivo(self, m: str) -> None:
        self.data[0] = m


class VT(Register):
    """
    Registro que indica o nome do arquivo com cenários de vento.
    """

    __slots__: list[str] = []

    IDENTIFIER = "VT  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            LiteralField(50, 4),
        ]
    )

    @property
    def arquivo(self) -> str | None:
        """
        O nome do arquivo com cenários de vento.

        :return: O nome do arquivo
        :rtype: str | None
        """
        return self.data[0]

    @arquivo.setter
    def arquivo(self, m: str) -> None:
        self.data[0] = m


class CS(Register):
    """
    Registro que habilita a consistência de dados.
    """

    __slots__: list[str] = []

    IDENTIFIER = "CS  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(1, 4),
        ]
    )

    @property
    def consistencia(self) -> int | None:
        """
        Habilita ou não a consistência de dados.

        :return: O nvalor do flag
        :rtype: int | None
        """
        return self.data[0]

    @consistencia.setter
    def consistencia(self, m: int) -> None:
        self.data[0] = m


class ACNUMPOS(Register):
    """
    Registro AC específico para alteração no número do posto.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  NUMPOS"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def codigo_posto(self) -> int | None:
        return self.data[1]

    @codigo_posto.setter
    def codigo_posto(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACNUMJUS(Register):
    """
    Registro AC específico para alteração na usina de jusante.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  NUMJUS"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        """
        O número da UHE conforme registro UH.

        :return: O número da UHE como `int`.
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def codigo_usina_jusante(self) -> int | None:
        """
        O número da UHE de jusante conforme registro UH.

        :return: O número da UHE como `int`.
        """
        return self.data[1]

    @codigo_usina_jusante.setter
    def codigo_usina_jusante(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        """
        O mês de validade da alteração de cadastro.

        :return: O mês como `str`.
        """
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        """
        A semana de validade da alteração de cadastro.

        :return: A semana como `int`
        """
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        """
        O ano de validade da alteração de cadastro.

        :return: O ano como `int`
        """
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACDESVIO(Register):
    """
    Registro AC específico para alteração na usina de jusante
    para canal de desvio e limite da vazão no canal.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  DESVIO"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranFloatField(10, 24, 2),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def codigo_usina_jusante(self) -> int | None:
        return self.data[1]

    @codigo_usina_jusante.setter
    def codigo_usina_jusante(self, u: int) -> None:
        self.data[1] = u

    @property
    def limite_vazao(self) -> float | None:
        return self.data[2]

    @limite_vazao.setter
    def limite_vazao(self, u: float) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACVOLMIN(Register):
    """
    Registro AC específico para alteração de volume mínimo.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  VOLMIN"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(10, 19, 2),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def volume(self) -> float | None:
        return self.data[1]

    @volume.setter
    def volume(self, u: float) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACVOLMAX(Register):
    """
    Registro AC específico para alteração de volume máximo.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  VOLMAX"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(10, 19, 2),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def volume(self) -> float | None:
        return self.data[1]

    @volume.setter
    def volume(self, u: float) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACCOTVOL(Register):
    """
    Registro AC específico para alteração de um coeficiente do
    polinômio cota-volume.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  COTVOL"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranFloatField(15, 24, 8, "D", implied_decimals=8),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def ordem(self) -> int | None:
        return self.data[1]

    @ordem.setter
    def ordem(self, u: int) -> None:
        self.data[1] = u

    @property
    def coeficiente(self) -> float | None:
        return self.data[2]

    @coeficiente.setter
    def coeficiente(self, u: float) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACCOTARE(Register):
    """
    Registro AC específico para alteração de um coeficiente do
    polinômio cota-área.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  COTARE"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranFloatField(15, 24, 8, "D", implied_decimals=8),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def ordem(self) -> int | None:
        return self.data[1]

    @ordem.setter
    def ordem(self, u: int) -> None:
        self.data[1] = u

    @property
    def coeficiente(self) -> float | None:
        return self.data[2]

    @coeficiente.setter
    def coeficiente(self, u: float) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACPROESP(Register):
    """
    Registro AC específico para alteração do coeficiente de perdas
    hidráulicas em função da queda bruta (%,m,k).
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  PROESP"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(10, 19, 3),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def produtibilidade(self) -> float | None:
        return self.data[1]

    @produtibilidade.setter
    def produtibilidade(self, u: float) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACPERHID(Register):
    """
    Registro AC específico para alteração do coeficiente de perdas
    hidráulicas em função da queda bruta (%,m,k).
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  PERHID"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(10, 19, 3),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def coeficiente(self) -> float | None:
        return self.data[1]

    @coeficiente.setter
    def coeficiente(self, u: float) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACNCHAVE(Register):
    """
    Registro AC específico para alteração do número da curva-chave
    (cota-vazão) e nível de jusante da faixa associada (m).
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  NCHAVE"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranFloatField(10, 24, 3),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def numero_curva(self) -> int | None:
        return self.data[1]

    @numero_curva.setter
    def numero_curva(self, u: int) -> None:
        self.data[1] = u

    @property
    def nivel(self) -> float | None:
        return self.data[2]

    @nivel.setter
    def nivel(self, u: float) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACCOTVAZ(Register):
    """
    Registro AC específico para alteração de um coeficiente do
    polinômio cota-vazão.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  COTVAZ"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranIntegerField(5, 24),
            FortranFloatField(15, 29, 8, "D", implied_decimals=8),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def indice_polimonio(self) -> int | None:
        return self.data[1]

    @indice_polimonio.setter
    def indice_polimonio(self, u: int) -> None:
        self.data[1] = u

    @property
    def ordem(self) -> int | None:
        return self.data[2]

    @ordem.setter
    def ordem(self, u: int) -> None:
        self.data[2] = u

    @property
    def coeficiente(self) -> float | None:
        return self.data[3]

    @coeficiente.setter
    def coeficiente(self, u: float) -> None:
        self.data[3] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACCOFEVA(Register):
    """
    Registro AC específico para alteração do coeficiente de evaporação
    mensal para cada mês.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  COFEVA"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranIntegerField(5, 24),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def mes_coeficiente(self) -> int | None:
        return self.data[1]

    @mes_coeficiente.setter
    def mes_coeficiente(self, u: int) -> None:
        self.data[1] = u

    @property
    def coeficiente(self) -> int | None:
        return self.data[2]

    @coeficiente.setter
    def coeficiente(self, u: int) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACNUMCON(Register):
    """
    Registro AC específico para alteração no número de conjuntos
    de máquinas.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  NUMCON"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def numero_conjuntos(self) -> int | None:
        return self.data[1]

    @numero_conjuntos.setter
    def numero_conjuntos(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACNUMMAQ(Register):
    """
    Registro AC específico para alteração do número de máquinas
    em cada conjunto de máquinas.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  NUMMAQ"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranIntegerField(5, 24),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def indice_conjunto(self) -> int | None:
        return self.data[1]

    @indice_conjunto.setter
    def indice_conjunto(self, u: int) -> None:
        self.data[1] = u

    @property
    def numero_maquinas(self) -> int | None:
        return self.data[2]

    @numero_maquinas.setter
    def numero_maquinas(self, u: int) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACPOTEFE(Register):
    """
    Registro AC específico para alteração da potência efetiva
    por unidade geradora em um conjunto de máquinas.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  POTEFE"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranFloatField(10, 24, 3),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def indice_conjunto(self) -> int | None:
        return self.data[1]

    @indice_conjunto.setter
    def indice_conjunto(self, u: int) -> None:
        self.data[1] = u

    @property
    def potencia(self) -> float | None:
        return self.data[2]

    @potencia.setter
    def potencia(self, u: float) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACALTEFE(Register):
    """
    Registro AC específico para alteração da altura efetiva
    de queda para um conjunto de máquinas.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  ALTEFE"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranFloatField(10, 24, 2),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def indice_conjunto(self) -> int | None:
        return self.data[1]

    @indice_conjunto.setter
    def indice_conjunto(self, u: int) -> None:
        self.data[1] = u

    @property
    def altura(self) -> float | None:
        return self.data[2]

    @altura.setter
    def altura(self, u: float) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACVAZEFE(Register):
    """
    Registro AC específico para alteração da vazão efetiva
    para um conjunto de máquinas.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  VAZEFE"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            FortranIntegerField(5, 24),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def indice_conjunto(self) -> int | None:
        return self.data[1]

    @indice_conjunto.setter
    def indice_conjunto(self, u: int) -> None:
        self.data[1] = u

    @property
    def vazao(self) -> int | None:
        return self.data[2]

    @vazao.setter
    def vazao(self, u: int) -> None:
        self.data[2] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACJUSMED(Register):
    """
    Registro AC específico para alteração da cota média do canal
    de fuga em metros.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  JUSMED"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(10, 19, 2),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def cota(self) -> float | None:
        return self.data[1]

    @cota.setter
    def cota(self, u: float) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACVERTJU(Register):
    """
    Registro AC específico para consideração da influência do vertimento
    no canal de fuga.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  VERTJU"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def considera_influencia(self) -> int | None:
        return self.data[1]

    @considera_influencia.setter
    def considera_influencia(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACVAZMIN(Register):
    """
    Registro AC específico para alteração da vazão mínima.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  VAZMIN"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def vazao(self) -> int | None:
        return self.data[1]

    @vazao.setter
    def vazao(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACTIPERH(Register):
    """
    Registro AC específico para alteração do tipo de perdas hidráulicas.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  TIPERH"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def tipo_perda(self) -> int | None:
        return self.data[1]

    @tipo_perda.setter
    def tipo_perda(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACJUSENA(Register):
    """
    Registro AC específico para alteração do índice de
    aproveitamento de jusante para cálculo das energias
    armazenada e afluente.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  JUSENA"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def codigo_usina_jusante(self) -> int | None:
        return self.data[1]

    @codigo_usina_jusante.setter
    def codigo_usina_jusante(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACVSVERT(Register):
    """
    Registro AC específico para alteração do volume mínimo para operação
    do vertedor.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  VSVERT"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(10, 19, 2),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def volume(self) -> float | None:
        return self.data[1]

    @volume.setter
    def volume(self, u: float) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACVMDESV(Register):
    """
    Registro AC específico para alteração do volume mínimo para operação
    do canal de desvio.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  VMDESV"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranFloatField(10, 19, 2),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def volume(self) -> float | None:
        return self.data[1]

    @volume.setter
    def volume(self, u: float) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class ACNPOSNW(Register):
    """
    Registro AC específico para alteração do posto de acoplamento
    com o NEWAVE.
    """

    __slots__: list[str] = []

    IDENTIFIER = r"AC  ([\d ]{1,3})  NPOSNW"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            FortranIntegerField(3, 4),
            FortranIntegerField(5, 19),
            LiteralField(3, 69),
            FortranIntegerField(2, 73),
            FortranIntegerField(4, 76),
        ]
    )

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        line = self.__class__.LINE.write(self.data)
        line = (
            self.__class__.IDENTIFIER[:2]  # type: ignore
            + line[2:9]
            + self.__class__.IDENTIFIER[18:]
            + line[15:]
        )
        file.write(line)
        return True

    @property
    def codigo_usina(self) -> int | None:
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, u: int) -> None:
        self.data[0] = u

    @property
    def codigo_posto(self) -> int | None:
        return self.data[1]

    @codigo_posto.setter
    def codigo_posto(self, u: int) -> None:
        self.data[1] = u

    @property
    def mes(self) -> str | None:
        return self.data[-3]

    @mes.setter
    def mes(self, m: str) -> None:
        self.data[-3] = m

    @property
    def semana(self) -> int | None:
        return self.data[-2]

    @semana.setter
    def semana(self, s: int) -> None:
        self.data[-2] = s

    @property
    def ano(self) -> int | None:
        return self.data[-1]

    @ano.setter
    def ano(self, m: int) -> None:
        self.data[-1] = m


class VL(Register):
    """
    Registro que define uma usina que sofre influência de vazão lateral
    na cota de jusante.
    """

    __slots__: list[str] = []

    IDENTIFIER = "VL  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4),
            FortranFloatField(15, 10, 2),
            FortranFloatField(
                size=15, starting_position=26, decimal_digits=9, format="E"
            ),
            FortranFloatField(
                size=15, starting_position=42, decimal_digits=9, format="E"
            ),
            FortranFloatField(
                size=15, starting_position=58, decimal_digits=9, format="E"
            ),
            FortranFloatField(
                size=15, starting_position=74, decimal_digits=9, format="E"
            ),
            FortranFloatField(
                size=15, starting_position=90, decimal_digits=9, format="E"
            ),
        ]
    )

    @property
    def codigo_usina_influenciada(self) -> int | None:
        """
        O código da UHE influenciada.

        :return: O código
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_influenciada.setter
    def codigo_usina_influenciada(self, c: int) -> None:
        self.data[0] = c

    @property
    def fator_impacto_defluencia(self) -> float | None:
        """
        O fator de impacto referente a defluência da usina influenciada.

        :return: O fator da defluência
        :rtype: float | None
        """
        return self.data[1]

    @fator_impacto_defluencia.setter
    def fator_impacto_defluencia(self, c: float) -> None:
        self.data[1] = c

    @property
    def coeficiente_a0(self) -> float | None:
        """
        O coeficiente de grau 0 do polinômio de jusante.

        :return: O coeficiente de grau 0 do polinômio
        :rtype: float | None
        """
        return self.data[2]

    @coeficiente_a0.setter
    def coeficiente_a0(self, c: float) -> None:
        self.data[2] = c

    @property
    def coeficiente_a1(self) -> float | None:
        """
        O coeficiente de grau 1 do polinômio de jusante.

        :return: O coeficiente de grau 1 do polinômio
        :rtype: float | None
        """
        return self.data[3]

    @coeficiente_a1.setter
    def coeficiente_a1(self, c: float) -> None:
        self.data[3] = c

    @property
    def coeficiente_a2(self) -> float | None:
        """
        O coeficiente de grau 2 do polinômio de jusante.

        :return: O coeficiente de grau 2 do polinômio
        :rtype: float | None
        """
        return self.data[4]

    @coeficiente_a2.setter
    def coeficiente_a2(self, c: float) -> None:
        self.data[4] = c

    @property
    def coeficiente_a3(self) -> float | None:
        """
        O coeficiente de grau 3 do polinômio de jusante.

        :return: O coeficiente de grau 3 do polinômio
        :rtype: float | None
        """
        return self.data[5]

    @coeficiente_a3.setter
    def coeficiente_a3(self, c: float) -> None:
        self.data[5] = c

    @property
    def coeficiente_a4(self) -> float | None:
        """
        O coeficiente de grau 4 do polinômio de jusante.

        :return: O coeficiente de grau 4 do polinômio
        :rtype: float | None
        """
        return self.data[6]

    @coeficiente_a4.setter
    def coeficiente_a4(self, c: float) -> None:
        self.data[6] = c


class VU(Register):
    """
    Registro que define uma usina que tem influência sobre a vazão de
    jusante da primeira.
    """

    __slots__: list[str] = []

    IDENTIFIER = "VU  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4),
            FortranIntegerField(4, 10),
            FortranFloatField(15, 16, 2),
        ]
    )

    @property
    def codigo_usina_influenciada(self) -> int | None:
        """
        O código da UHE influenciada.

        :return: O código
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_influenciada.setter
    def codigo_usina_influenciada(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_usina_influenciadora(self) -> int | None:
        """
        O código da UHE cuja vazão defluente influencia
        lateralmente.

        :return: O código
        :rtype: int | None
        """
        return self.data[1]

    @codigo_usina_influenciadora.setter
    def codigo_usina_influenciadora(self, c: int) -> None:
        self.data[1] = c

    @property
    def fator_impacto_defluencia(self) -> float | None:
        """
        O fator de impacto referente a defluência da usina influenciadora.

        :return: O fator da defluência
        :rtype: float | None
        """
        return self.data[2]

    @fator_impacto_defluencia.setter
    def fator_impacto_defluencia(self, c: float) -> None:
        self.data[2] = c


class VA(Register):
    """
    Registro que define um posto de vazão que tem influência sobre a vazão de
    jusante da primeira.
    """

    __slots__: list[str] = []

    IDENTIFIER = "VA  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            FortranIntegerField(4, 4),
            FortranIntegerField(4, 10),
            FortranFloatField(15, 16, 2),
        ]
    )

    @property
    def codigo_usina_influenciada(self) -> int | None:
        """
        O código da UHE influenciada.

        :return: O código
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_influenciada.setter
    def codigo_usina_influenciada(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_posto_influenciador(self) -> int | None:
        """
        O código do posto cuja vazão incremental influencia
        lateralmente.

        :return: O código
        :rtype: int | None
        """
        return self.data[1]

    @codigo_posto_influenciador.setter
    def codigo_posto_influenciador(self, c: int) -> None:
        self.data[1] = c

    @property
    def fator_impacto_incremental(self) -> float | None:
        """
        O fator de impacto referente a incremental do posto influenciador.

        :return: O fator da vazão incremental
        :rtype: float | None
        """
        return self.data[2]

    @fator_impacto_incremental.setter
    def fator_impacto_incremental(self, c: float) -> None:
        self.data[2] = c
