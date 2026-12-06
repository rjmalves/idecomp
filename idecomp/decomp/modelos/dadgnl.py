from typing import IO, Any

from cfinterface.components.field import Field
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register

from idecomp.decomp.modelos.campos.fortranfloatfield import FortranFloatField


class TG(Register):
    """
    Registro que contém o cadastro das térmicas a GNL
    """

    __slots__: list[str] = []

    IDENTIFIER = "TG  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            IntegerField(3, 4),
            IntegerField(2, 9),
            LiteralField(10, 14),
            IntegerField(2, 24),
            FloatField(5, 29, 1),
            FloatField(5, 34, 1),
            FortranFloatField(10, 39, 2, implied_decimals=2),
            FloatField(5, 49, 1),
            FloatField(5, 54, 1),
            FortranFloatField(10, 59, 2, implied_decimals=2),
            FloatField(5, 69, 1),
            FloatField(5, 74, 1),
            FortranFloatField(10, 79, 2, implied_decimals=2),
            FloatField(5, 89, 1),
            FloatField(5, 94, 1),
            FortranFloatField(10, 99, 2, implied_decimals=2),
            FloatField(5, 109, 1),
            FloatField(5, 114, 1),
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
        :rtype: Optional[int]
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado de cadastro da UTE.

        :return: O código do submercado como um `int`.
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, c: int) -> None:
        self.data[1] = c

    @property
    def nome(self) -> str | None:
        """
        O nome de cadastro da UTE.

        :return: O nome.
        :rtype: Optional[str]
        """
        return self.data[2]

    @nome.setter
    def nome(self, nome: str) -> None:
        self.data[2] = nome

    @property
    def estagio(self) -> int | None:
        """
        O estágio do despacho da UTE.

        :return: O estágio.
        :rtype: Optional[int]
        """
        return self.data[3]

    @estagio.setter
    def estagio(self, estagio: int) -> None:
        self.data[3] = estagio

    @property
    def inflexibilidade(self) -> list[float]:
        """
        A inflexibilidade da UTE por patamar.

        :return: A inflexibilidade.
        :rtype: Optional[list[float]]
        """
        return [v for v in self.data[4::3] if v is not None]

    @inflexibilidade.setter
    def inflexibilidade(self, inflex: list[float]) -> None:
        self.__atualiza_dados_lista(inflex, 4, 3)

    @property
    def disponibilidade(self) -> list[float]:
        """
        A disponibilidade da UTE por patamar.

        :return: A disponibilidade.
        :rtype: Optional[list[float]]
        """
        return [v for v in self.data[5::3] if v is not None]

    @disponibilidade.setter
    def disponibilidade(self, disp: list[float]) -> None:
        self.__atualiza_dados_lista(disp, 5, 3)

    @property
    def cvu(self) -> list[float]:
        """
        Os CVUs da UTE por patamar.

        :return: Os CVUs.
        :rtype: Optional[list[float]]
        """
        return [v for v in self.data[6::3] if v is not None]

    @cvu.setter
    def cvu(self, cvu: list[float]) -> None:
        self.__atualiza_dados_lista(cvu, 6, 3)


class GS(Register):
    """
    Registro que contém o número de semanas dos meses envolvidos
    no estudo.
    """

    __slots__: list[str] = []

    IDENTIFIER = "GS  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            IntegerField(2, 4),
            IntegerField(1, 9),
        ]
    )

    @property
    def mes(self) -> int | None:
        """
        O índice do mês associado ao registro GS

        :return: O índice.
        :rtype: Optional[int]
        """
        return self.data[0]

    @mes.setter
    def mes(self, m: int) -> None:
        self.data[0] = m

    @property
    def semanas(self) -> int | None:
        """
        O número de semanas do mês associado ao registro GS

        :return: O número de semanas.
        :rtype: Optional[int]
        """
        return self.data[1]

    @semanas.setter
    def semanas(self, s: int) -> None:
        self.data[1] = s


class NL(Register):
    """
    Registro que contém o número de lags para o despacho de cada térmica
    de despacho antecipado em cada subsistema.
    """

    __slots__: list[str] = []

    IDENTIFIER = "NL  "
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            IntegerField(3, 4),
            IntegerField(2, 9),
            IntegerField(1, 14),
        ]
    )

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UTE associada ao registro NL

        :return: O código.
        :rtype: Optional[int]
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado de despacho da UTE

        :return: O código do submercado.
        :rtype: Optional[int]
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[1] = s

    @property
    def lag(self) -> int | None:
        """
        O lag de despacho da UTE

        :return: O lag
        :rtype: Optional[int]
        """
        return self.data[2]

    @lag.setter
    def lag(self, lag: int) -> None:
        self.data[2] = lag


# Manual do Usuário do DECOMP (versão 32.15.2), seção 3.5.4: cada patamar do
# registro GL ocupa 15 colunas a partir da coluna 20, e a data de início da
# semana vem logo após a duração do último patamar.
_COLUNAS_PATAMAR_GL = 15
_MAX_PATAMARES_GL = 5


def _linha_gl(num_patamares: int) -> Line:
    campos: list[Field] = [
        IntegerField(3, 4),
        IntegerField(2, 9),
        IntegerField(2, 14),
    ]
    for p in range(num_patamares):
        inicio = 19 + _COLUNAS_PATAMAR_GL * p
        campos += [FloatField(10, inicio, 2), FloatField(5, inicio + 10, 0)]
    campos.append(
        LiteralField(8, 35 + _COLUNAS_PATAMAR_GL * (num_patamares - 1))
    )
    return Line(campos)


def _num_patamares_gl(linha: str) -> int:
    # O ano de início termina na coluna 43 com 1 patamar, e 15 colunas
    # depois a cada patamar a mais.
    fim = len(linha.rstrip())
    patamares_a_mais, resto = divmod(fim - 43, _COLUNAS_PATAMAR_GL)
    num_patamares = patamares_a_mais + 1
    data = linha[fim - 8 : fim].replace(" ", "")
    if (
        resto != 0
        or not 1 <= num_patamares <= _MAX_PATAMARES_GL
        or not data.isdigit()
    ):
        raise ValueError(
            "Registro GL sem a data de início logo após a duração do último"
            f" patamar, com 1 a {_MAX_PATAMARES_GL} patamares: {linha!r}"
        )
    return num_patamares


class GL(Register):
    """
    Registro com a geração comandada de uma UTE GNL em uma semana, por
    patamar, com a duração de cada patamar e a data de início da semana.

    O registro tem de 1 a 5 patamares. O número de patamares de cada linha
    vem da posição da data de início, que é o campo logo após a duração do
    último patamar. Uma linha sem a data nessa posição gera `ValueError`.
    """

    __slots__: list[str] = []

    IDENTIFIER = "GL  "
    IDENTIFIER_DIGITS = 4
    LINE = _linha_gl(3)

    # Override
    def read(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        linha = file.readline()
        self.data = _linha_gl(_num_patamares_gl(linha)).read(linha)
        return True

    # Override
    def write(
        self, file: IO[Any], storage: str = "", *args: Any, **kwargs: Any
    ) -> bool:
        if not self.empty:
            campos: list[Field] = [LiteralField(self.IDENTIFIER_DIGITS, 0)]
            campos += _linha_gl(len(self.geracao)).fields
            file.write(Line(campos).write([self.IDENTIFIER] + self.data))
        return True

    @property
    def codigo_usina(self) -> int | None:
        """
        O código da UTE despachada no registro GL

        :return: O código.
        :rtype: Optional[int]
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_submercado(self) -> int | None:
        """
        O código do submercado de despacho da UTE

        :return: O código do submercado.
        :rtype: Optional[int]
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, e: int) -> None:
        self.data[1] = e

    @property
    def estagio(self) -> int | None:
        """
        O estágio de despacho da UTE

        :return: O estágio.
        :rtype: Optional[int]
        """
        return self.data[2]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[2] = e

    @property
    def geracao(self) -> list[float | None]:
        """
        A geração comandada da UTE em cada patamar, em MWmed. Um campo em
        branco é None na sua posição.

        :return: As gerações, uma por patamar.
        :rtype: list[float | None]
        """
        return self.data[3:-1:2]

    @geracao.setter
    def geracao(self, gers: list[float | None]) -> None:
        novos = len(gers)
        atuais = len(self.geracao)
        if novos != atuais:
            raise ValueError(
                "Número de gerações incompatível. De"
                + f"vem ser fornecidos {atuais}, mas foram {novos}"
            )
        self.data[3:-1:2] = gers

    @property
    def duracao(self) -> list[float | None]:
        """
        A duração de cada patamar, em horas. Um campo em branco é None na
        sua posição: o DECOMP calcula as durações das semanas após o seu
        horizonte.

        :return: As durações, uma por patamar.
        :rtype: list[float | None]
        """
        return self.data[4:-1:2]

    @duracao.setter
    def duracao(self, durs: list[float | None]) -> None:
        novos = len(durs)
        atuais = len(self.duracao)
        if novos != atuais:
            raise ValueError(
                "Número de durações incompatível. De"
                + f"vem ser fornecidos {atuais}, mas foram {novos}"
            )
        self.data[4:-1:2] = durs

    @property
    def data_inicio(self) -> str | None:
        """
        A data de início da semana operativa.

        :return: A data no formato DDMMYYYY.
        :rtype: Optional[str]
        """
        return self.data[-1]

    @data_inicio.setter
    def data_inicio(self, d: str) -> None:
        self.data[-1] = d
