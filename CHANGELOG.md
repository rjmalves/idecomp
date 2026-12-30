# Changelog

Todas as mudancas relevantes deste projeto serao documentadas neste arquivo.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [Nao Publicado]

### Corrigido

- `mapcut`: a leitura do registro de GNL usava `len(patamares_por_estagio) * ngnl` para o terceiro bloco e avançava o deslocamento de `dados_gnl` com `4 * ngnl` em vez de `3 * ngnl`, causando `IndexError` em decks de final de mês (`RV3`/`RV4`, 3 estágios) e perda silenciosa de estágios intermediários com promoção de códigos para `float64` em decks com 6 ou 7 estágios. O leitor passa a usar a soma real de `numero_patamares` e o deslocamento `1 + 3 * ngnl + sum(numero_patamares)`, preservando `codigo_submercado` como `int`.
- `mapcut`: `dados_tempo_viagem` não reiniciava os acumuladores entre usinas e sobrescrevia `offset` em vez de incrementá-lo, duplicando registros a partir da segunda UHE (ex.: 48 em vez de 32 linhas em `mapcut.rv2`), e `__le_setimo_oitavo_registros` indexava `lag_tempo_viagem_por_uhe` por `(uhe * est) - 1` em vez de `(uhe - 1) * numero_estagios + (est - 1)`. Adicionada também guarda para retornar `[]` em `lag_tempo_viagem_por_uhe` quando não há UHE com tempo de viagem (evitando a fatia `-0:`).
- `mapcut`: `registro_ultimo_corte_no` atribuía o índice do primeiro nó do estágio à coluna `estagio` em vez do número ordinal do estágio (`index + 1`).

## [1.22.0] - 2026-12-21

### Adicionado

- Propriedade `dados_enchimento_volume_morto` da classe `Relato`, com a tabela "Relatorio dos Dados de Enchimento de Volume Morto" do `relato`: por UHE, o nome (`nome_usina`), o volume morto, o volume inicial e a meta de enchimento, em hm3 (`volume_morto`, `volume_inicial` e `meta_enchimento`), e a taxa de enchimento de cada estágio, em m3/s (`taxa_enchimento_1` a `taxa_enchimento_N`), com os nomes das colunas do método `vm` da classe `Dadger` com `df=True`. A taxa da tabela é a que o DECOMP usa: quando a taxa do registro `VM` encheria mais que o volume morto, o DECOMP a reduz, e o `relato` mostra a taxa reduzida, como 20,5 m3/s no lugar dos 30 m3/s do `dadger` no segundo estágio de um caso mensal. As colunas vêm da linha separadora da tabela (`X---X---X`), com uma taxa por estágio do caso, e uma linha separadora sem colunas de estágio gera `ValueError`.

## [1.21.0] - 2026-12-06

### Corrigido

- As listas por estágio ou por patamar dos registros do `dadger` descartavam um campo em branco no meio do registro, e os valores seguintes passavam a uma posição anterior, sem aviso: em `VM  301    80.  80.       80.`, a taxa do estágio 4 era retornada como a do estágio 3. Um campo em branco antes do último valor passa a ser `None` na sua posição, e os campos em branco ao final continuam fora da lista. O DECOMP lê esse campo como zero. Com `df=True`, o campo é `NaN` na sua própria coluna, e os métodos de atribuição aceitam `None`, escrito como campo em branco. As propriedades passam a ser tipadas como `list[float | None] | None`. Os registros sem campos em branco no meio são lidos como antes. As propriedades corrigidas são `taxa_enchimento` do `VM`, `vazao_defluente_minima` do `DF`, `manutencao` do `MP` e do `MT`, `fator` do `FD`, `volume` do `VE`, `vazao` do `VI`, do `QI` e do `RQ`, `ena` do `EA` e do `ES`, `taxa` do `TI`, `inflexibilidade`, `disponibilidade` e `cvu` do `CT`, `carga` e `duracao` do `DP`, `geracao` do `PQ` e `limite_superior` e `custo` do `CD`.
- `dadgnl`: o registro `GL` era lido sempre com 3 patamares, com a data de início da semana nas colunas 66 a 73. Pelo Manual do Usuário do DECOMP (versão 32.15.2, seção 3.5.4), a data vem logo após a duração do último patamar. Com 1 ou 2 patamares, a data era lida como uma geração; com 4 ou 5, a data recebia parte da geração do patamar 4 e os patamares 4 e 5 eram perdidos. Nos dois casos, escrever o arquivo lido corrompia a linha. O número de patamares de cada linha, de 1 a 5, passa a vir da posição da data, e uma linha sem a data logo após o último patamar gera `ValueError`. As propriedades `geracao` e `duracao` têm um valor por patamar, com `None` nos campos em branco. Com `df=True`, o método `gl` da classe `Dadgnl` tem uma coluna por patamar do registro com mais patamares, com `NaN` nos patamares que faltam nos demais.
- `relgnl`: as tabelas `usinas_termicas` e `relatorio_operacao_termica` da classe `Relgnl` eram lidas nas colunas de 3 patamares, e `comandos_usinas_registros_tg` e `comandos_usinas_restricoes_eletricas` falhavam com `ValueError` com outro número de patamares. As colunas de cada tabela passam a vir da sua linha separadora (`X---X---X`), com as colunas `..._patamar_N` de cada patamar do caso.
- `relgnl`: nas linhas `MENSAL` e `Mes` da tabela `relatorio_operacao_termica`, uma duração de 100 h ou mais começa uma coluna à esquerda do seu campo, e o primeiro dígito era descartado: 115.64 era lido como 15.64. Essas durações passam a ser lidas inteiras, então os valores dessas linhas mudam para quem já lia esses arquivos.

## [1.20.0] - 2026-12-06

### Adicionado

- Propriedade `tempos_iteracoes` da classe `Decomptim`, com uma linha por iteração concluída do processo iterativo e as colunas `iteracao`, `envio_variaveis`, `descida_1a_parte`, `descida_2a_parte`, `retorno` e `total`. A iteração final truncada é descartada, e uma fase ausente em uma iteração concluída vale zero [#105](https://github.com/rjmalves/idecomp/pull/105) (@renanmaciel-84).
- Propriedades `versao_modelo`, `caso`, `data_hora_inicio`, `numero_processadores`, `plataforma` e `pacote_otimizacao` da classe `Decomptim`, com os dados do cabeçalho do `decomp.tim`. Cada uma retorna `None` quando a linha não existe no arquivo [#105](https://github.com/rjmalves/idecomp/pull/105) (@renanmaciel-84).
- Registros `VM` e `DF` e métodos `vm` e `df_` da classe `Dadger`, com o enchimento de volume morto das UHEs (Manual do Usuário do DECOMP, versão 32.15.2, seção 3.4.6.10): a taxa de enchimento (`taxa_enchimento`, em m3/s) e a vazão defluente mínima obrigatória durante o enchimento (`vazao_defluente_minima`, em m3/s), por estágio do estudo, com filtro por `codigo_usina` e suporte a `df=True`. O método do registro `DF` tem o sublinhado ao final porque `df` é o argumento que retorna os registros como um `DataFrame`. Como no `MP`, os estágios em branco não entram na lista. Essas linhas eram mantidas apenas como texto. A ordem dos registros, `VM` e depois `DF` de cada UHE, não é verificada.

### Modificado

- A tabela `tempos_etapas` da classe `Decomptim` passa a ter cinco linhas em todas as versões do DECOMP: `Leitura de Dados`, `Convergencia`, `Simulacao Final`, `Impressao` e `Tempo Total`, e a soma das quatro primeiras é igual ao `Tempo Total`. A linha `Impressao` das versões anteriores à 32.15, que tinha o tempo do bloco final, passa a se chamar `Simulacao Final`, e `Impressao` vale zero nelas. Quem filtra a tabela pela etapa `Impressao` em arquivos dessas versões deve passar a filtrar por `Simulacao Final` [#105](https://github.com/rjmalves/idecomp/pull/105) (@renanmaciel-84).

### Corrigido

- `decomp.tim`: a partir da versão 32.15 do DECOMP, o arquivo tem o bloco final `Sim. Final` e a linha `Tempo de Impressao`. O tempo do bloco `Sim. Final` era somado ao tempo de `Convergencia` e o `Tempo de Impressao` não era lido, então a linha `Impressao` da tabela `tempos_etapas` da classe `Decomptim` valia zero e as etapas não somavam o `Tempo Total` (302 s contra 531 s no arquivo da versão 32.15.1). Esses tempos passam a ser lidos nas suas próprias linhas, e um arquivo truncado no meio da execução é lido até onde chega [#105](https://github.com/rjmalves/idecomp/pull/105) (@renanmaciel-84).
- Com `df=True`, os métodos de acesso da classe `Dadger` a registros com valores por estágio, como `mp` e `ve`, geravam `ValueError` quando um registro tinha mais estágios que o primeiro do arquivo. O `DataFrame` passa a ter uma coluna por estágio do registro com mais estágios, com `NaN` nos estágios que faltam nos demais.

## [1.19.0] - 2026-11-24

### Adicionado

- Método estático `compara_leitura_decomp` da classe `Dadger`, que compara dois arquivos `dadger` como o DECOMP os lê, nas colunas do Manual do Usuário do DECOMP (versão 31), e retorna as diferenças em um `DataFrame`, com a linha, o registro, as colunas, os textos e os valores lidos de cada uma. Serve para verificar se um `dadger` escrito pela `idecomp` é lido pelo DECOMP como o original. Os campos numéricos são lidos como no Fortran, as linhas de comentário são ignoradas, e as colunas fora dos campos do manual e as linhas dos registros que o manual não descreve (`CX` e `VT`) são comparadas como texto. Os campos de texto são comparados sem os brancos à direita, mas os brancos à esquerda são significativos: como a `idecomp` descarta os brancos à esquerda ao ler um campo de texto, um nome com brancos à esquerda no arquivo original aparece como diferença depois da escrita.
- Módulo `idecomp.decomp.modelos.dadger_manual`, com as colunas de cada registro do `dadger` no manual do DECOMP (`CAMPOS`), os campos que a `idecomp` lê e o manual não documenta (`EXTENSOES`) e a comparação de duas linhas (`compara_linhas`).
- Propriedade `tolerancia_simulacao_final` no registro `HE` e filtro de mesmo nome no método `he` da classe `Dadger`, com o flag da coluna 107 que indica se é considerada a tolerância de 0,01 MWmes na verificação das restrições RHE na simulação final.

### Modificado

- Os registros `CI`, `CE`, `PQ`, `RQ` e `HE` lidos de um `dadger` passam a ter mais elementos em `data`, com `None` nos campos em branco, e são escritos com brancos até o último campo do manual, como já ocorria nos demais registros. As propriedades `limite_inferior`, `limite_superior`, `custo` e `fator_perdas` dos registros `CI` e `CE` continuam a se referir ao leiaute com 3 patamares.

### Corrigido

- `AC POTEFE`: a potência efetiva era lida e escrita nas colunas 25-35, uma a mais que o campo F10.0 do manual (colunas 25-34). Uma potência como `611.111`, reescrita pela `idecomp`, era lida pelo DECOMP como `611.11`, o que alterava os resultados do caso.
- Os campos reais do `dadger` eram escritos com o número de casas decimais do modelo, o que arredondava os valores informados no deck com mais casas: os limites `3.571` de um registro `CT`, por exemplo, eram reescritos como `3.57`. A escrita passa a usar o número de casas do modelo apenas quando ele reproduz o valor; caso contrário, usa o texto mais curto que reproduz o valor e cabe no campo, em notação exponencial se necessário, como `1.E+21`. Um valor que não cabe no campo de nenhuma forma gera `ValueError`, e não é mais escrito além das colunas do campo.
- A escrita dos campos do `dadger` em formato exponencial cortava o expoente quando o texto não cabia no campo.
- Os campos inteiros e reais do `dadger` passam a ser lidos como o DECOMP os lê: os brancos dentro do campo são ignorados, como em `1 2`, lido como `12`, e o expoente pode vir sem letra, como em `1.0+21`. Esses campos eram lidos como `None`. Um inteiro que não cabe no seu campo passa a gerar `ValueError` na escrita, e não é mais escrito além das colunas do campo.
- `TE`: o título era lido com 75 caracteres, e os 5 últimos dos 80 do manual eram perdidos na escrita.
- `UH`: a vazão defluente mínima era lida nas colunas 26-35, e não nas colunas 25-34 do manual.
- `RE`, `LU`, `FU`, `FT`, `FI` e `FE`: o código da restrição era lido nas colunas 5-7, e não nas colunas 5-8 do manual, e um código com 4 dígitos era lido sem o último. Os códigos com até 3 dígitos continuam a ser escritos nas colunas 5-7, como nos decks.
- `PV`: os campos eram lidos uma coluna à direita: a penalidade e a tolerância nas colunas 6-25 e 29-48, e não nas colunas 5-24 e 28-47 do manual. Os demais campos, que o manual não documenta, foram deslocados da mesma forma.
- `EA`: as ENAs eram lidas a partir da coluna 12, e não da coluna 10 do manual.
- `FP`: a tolerância para desvio era lida nas colunas 67-71, e não nas colunas 67-69 do manual.
- `HE`: o nome do arquivo de produtibilidades era lido com 12 caracteres, e não com os 60 do manual (colunas 46-105).
- `RQ`: só eram lidas as vazões dos 8 primeiros estágios, e não as dos 24 do manual.
- `CI` e `CE`: os campos dos patamares 4 e 5 e o fator de perdas com 5 patamares (colunas 130-134) eram perdidos na escrita. No registro `PQ`, o mesmo ocorria com o fator de perdas com 5 patamares (colunas 50-54).

## [1.18.3] - 2026-11-03

### Corrigido

- `dec_oper_sist.csv`: a partir da versão 32.9 do DECOMP, o arquivo tem a coluna `ANDE` (carga da ANDE) entre `IntercLiq` e `Itaipu50`. O arquivo era lido sem erro, mas com as colunas deslocadas a partir dela: `itaipu_50MW` recebia a carga da ANDE e `earm_final_percentual` recebia a energia armazenada final. A tabela da classe `DecOperSist` passa a ter a coluna `ande_MW`, e o formato é registrado na versão `32.9` [#103](https://github.com/rjmalves/idecomp/pull/103) (@jhuliamacedo).

### Modificado

- A leitura padrão da classe `DecOperSist` passa a usar o formato da versão 32.9. Os arquivos de versões anteriores devem ser lidos informando a versão, como em `DecOperSist.read(caminho, version="31.14")`. Como o `cfinterface` compara as versões como texto, uma versão de 32.10 a 32.99 informada em `version=` (como `"32.15.1"`) ainda seleciona o formato anterior à 32.9 e lê as colunas deslocadas. Os arquivos dessas versões devem ser lidos sem `version=` ou com `version="32.9"` [#103](https://github.com/rjmalves/idecomp/pull/103) (@jhuliamacedo).

## [1.18.2] - 2026-10-30

### Corrigido

- LIBS (`restricao-eletrica.csv`): os registros de `Restricoes` casavam com qualquer linha que começasse pelo seu identificador. Uma linha de um card que o `idecomp` não modela, mas que começa com `RE` (como um `RE-LIM-FOR-PER-PAT` digitado errado), era lida como um registro `RE`, com o código e a fórmula tirados dos seus campos, e só a ordem de leitura evitava que `RESTRICAO-ELETRICA-FORMULA` lesse as linhas de `RESTRICAO-ELETRICA-FORMULA-PERIODO-PATAMAR`. Uma linha só passa a ser lida como registro quando o seu primeiro campo é exatamente o identificador; as demais são mantidas como texto e reescritas sem alterações. Os arquivos que só têm os registros conhecidos são lidos como antes.

## [1.18.1] - 2026-10-30

### Modificado

- Versão mínima de `cfinterface` elevada para `1.10.3`, que lê como `None` os campos que faltam no fim de uma linha delimitada por `;`.

### Corrigido

- Uma linha dos arquivos das LIBS com menos campos que o seu registro recebia, nos campos que faltavam, os valores da linha anterior do mesmo registro. No `indices.csv`, uma linha como `RESTRICAO-ELETRICA-ESPECIAL;Restricoes`, sem o arquivo, apontava para o arquivo da linha anterior. Esses campos passam a ser lidos como `None`.

## [1.18.0] - 2026-10-30

### Adicionado

- Registro `FE` e método `fe` da classe `Dadger`, com os coeficientes dos contratos de importação e exportação de energia nas restrições elétricas, com filtros por `codigo_restricao`, `estagio`, `numero_contrato`, `codigo_submercado` e `coeficiente` e suporte a `df=True`.
- Registros `HA`, `LA` e `CA` e métodos `ha`, `la` e `ca` da classe `Dadger`, para as restrições de afluência: o horizonte de cada restrição, os limites inferior e superior por estágio e as usinas da restrição. Como o `lv`, o método `la` cria o registro de um estágio do horizonte do `HA` que ainda não tenha limites, a partir do último estágio definido.
- Propriedades `indice_conjunto` e `altura` no registro `ACALTEFE`, com o conjunto de máquinas e a altura efetiva da modificação `AC ALTEFE`.
- Classe `Indices` e registro `RegistroIndice` em `idecomp.libs`, para o arquivo de índices das LIBS (`indices.csv`), que associa cada identificador de card das LIBS ao arquivo com os seus registros. O método `indices` filtra por `identificador` e `arquivo` e tem suporte a `df=True`. Os valores são lidos sem os espaços em torno, os identificadores não são convertidos para maiúsculas, identificadores repetidos são mantidos como registros separados e as linhas iniciadas por `&` são comentários.
- Sobrecargas (`typing.overload`) sobre o argumento `df` em todos os métodos de acesso a registros das classes `Dadger` e `Dadgnl` e dos arquivos das LIBS, para que verificadores de tipo reconheçam o retorno `pd.DataFrame` com `df=True` e o registro, a lista de registros ou `None` com `df=False`.

### Modificado

- O método `ac` da classe `Dadger` aceita `codigo_usina=None`, que retorna a modificação de todas as usinas, e o retorno passa a ser tipado pela classe informada em `modificacao`.
- A classe `Restricoes` passa a ser exportada por `idecomp.libs`, como as classes `Renovaveis` e `UsinasHidreletricas`.

### Corrigido

- Os registros `CX`, `CS`, `PD`, `PE`, `PU`, `PV`, `RC` e `TS` eram modelados, mas não estavam entre os registros lidos pela classe `Dadger`: as linhas eram mantidas apenas como texto, e os métodos de acesso `cx`, `cs`, `pd`, `pe`, `pu`, `pv`, `rc` e `ts` sempre retornavam `None`. A escrita do arquivo não muda.
- O método `ea` da classe `Dadger` repassava o argumento `df` como filtro dos registros e gerava `AttributeError` sempre que o `dadger` tinha registros `EA`.

## [1.17.1] - 2026-10-25

### Corrigido

- Quando o DECOMP imprime as notas de inviabilidade logo após os CMOs, como em `- VER DEFINICAO DA INVIABILIDADE PARA ESTAGIO  1 ...`, a tabela `relatorio_operacao_custos` da classe `Relato` lia as notas como subsistemas e ganhava colunas vazias, como `cmo_AG` e `cmo_AZ`.

## [1.17.0] - 2026-10-25

### Adicionado

- Colunas `custo_presente_nominal`, `geracao_termica_minima`, `contrato_importacao_minimo`, `contrato_importacao`, `contrato_exportacao_minimo` e `contrato_exportacao` na tabela `relatorio_operacao_custos` da classe `Relato`, com as parcelas do custo do estágio que eram ignoradas na leitura do relatório da operação. O `custo_presente` é atualizado para valor presente, enquanto o `custo_presente_nominal` e as parcelas são nominais. As colunas seguem a ordem do relatório, o que desloca as colunas a partir do `custo_presente`.

## [1.16.0] - 2026-10-24

### Adicionado

- Registros `PEEGeracaoPeriodoPatamar` e `PEEGeracaoPeriodoPatamarComPeriodoFinal` e método `pee_ger_per_pat` da classe `Renovaveis`, para o card `PEE-GER-PER-PAT` do arquivo de renováveis, com a geração determinística dos parques eólicos equivalentes, sem a dimensão de cenários do `PEE-GER-PER-PAT-CEN`. Os layouts de período único e de intervalo de períodos são lidos, e `df=True` combina os dois [#96](https://github.com/rjmalves/idecomp/pull/96) (@jhuliamacedo).

### Corrigido

- Valores com mais de 8 caracteres eram cortados na leitura da geração do card `PEE-GER-PER-PAT-CEN` e da potência do `PEE-POT-INST-PER`, no arquivo de renováveis, e do nível de montante do `HIDRELETRICA-CURVAJUSANTE`, na classe `UsinasHidreletricas` (`17699.689` era lido como `17699.68`). A geração do `PEE-GER-PER-PAT-CEN` também passa a ser escrita com 6 casas decimais, em vez de 4 [#96](https://github.com/rjmalves/idecomp/pull/96) (@jhuliamacedo).
- Os campos `Fw.d` e `Ew.d` com `d > 0` no manual do DECOMP passam a ser lidos com o ponto decimal implícito do Fortran, como o DECOMP os lê: em `F10.2`, `299` é lido como `2.99`, e não `299.0`, enquanto `299.` e `296.52` continuam lidos como escritos. São os custos dos registros `CT`, `CD`, `CI` e `CE` do `dadger` e `TG` do `dadgnl`, as tolerâncias do `TS` e os coeficientes do `AC` `COTVOL`, `COTARE` e `COTVAZ`, que passam a ser sempre escritos com ponto decimal (um valor que não caiba no campo com o ponto gera erro).
- O campo 5 do registro `TS` era lido nas colunas da tolerância secundária, e a escrita do registro sobrescrevia essa tolerância e descartava o campo 5.
- Os coeficientes do `AC` `COTVOL` e `COTVAZ` eram escritos com 3 casas decimais, o que zerava os coeficientes pequenos (`-1.234567E-06` era escrito como `-0.000`). Passam a ser escritos em notação científica, como os do `COTARE`.

## [1.15.1] - 2026-10-22

### Corrigido

- Em decks com mais de um estágio estocástico, como os mensais, a leitura do `vazoes.rvX` dimensionava errado os registros de cenários gerados, e os registros seguintes eram lidos deslocados ou a leitura falhava. A tabela `probabilidades` da classe `Vazoes` também supunha que apenas o último estágio era estocástico e passa a atribuir o `estagio` de cada nó pelas aberturas de cada estágio [#95](https://github.com/rjmalves/idecomp/pull/95) (@renanmaciel-84).

## [1.15.0] - 2026-10-19

### Adicionado

- Método `ez` na classe `Dadger` para o registro `EZ`, o percentual do volume útil de cada usina de um subsistema acoplado hidraulicamente considerado na energia armazenada do subsistema de jusante, com filtros por `codigo_usina` e `volume` e suporte a `df=True`.

### Corrigido

- A documentação do registro `EZ` descrevia o campo `volume` como percentual do volume máximo, e não do volume útil, como no manual do DECOMP. O nome da propriedade foi mantido.

## [1.14.2] - 2026-08-11

### Corrigido

- O card `PEE-GER-PER-PAT-CEN` do `renovaveis.csv` tem dois layouts, de período único (5 campos) e de intervalo de períodos (6 campos, com `PerFin`), e a correção da 1.14.1 deixou de ler o segundo. Os dois passam a ser lidos, pelos registros `PEEGeracaoPeriodoPatamarCenario` e `PEEGeracaoPeriodoPatamarCenarioComPeriodoFinal`, e o método `pee_ger_per_pat_cen` da classe `Renovaveis` os combina, com a coluna `estagio_final` quando há o layout de intervalo.

## [1.14.1] - 2026-08-11

### Corrigido

- O registro `PEE-GER-PER-PAT-CEN` (`PEEGeracaoPeriodoPatamarCenario`) era declarado com um campo `estagio_final` que o card não tem, e a geração era lida na coluna `cenario`, com `geracao` sempre `None`. O registro passa a ter 5 campos, e o método `pee_ger_per_pat_cen` da classe `Renovaveis` perde o parâmetro `estagio_final` e tem `estagio_inicial` renomeado para `estagio`.

## [1.14.0] - 2026-08-10

### Adicionado

- Cards `EXPRESSAO-ELETRICA`, `RESTRICAO-ELETRICA-INEQUACAO` e `RESTRICAO-ELETRICA-INEQUACAO-PERIODO-PATAMAR` da funcionalidade `RESTRICAO-ELETRICA-ESPECIAL` das LIBS, com os registros `RegistroExpressaoEletrica`, `RegistroRestricaoEletricaInequacao` e `RegistroRestricaoEletricaInequacaoPeriodoPatamar` e os métodos `expressao_eletrica`, `restricao_eletrica_inequacao` e `restricao_eletrica_inequacao_periodo_patamar` da classe `Restricoes`, com filtros e suporte a `df=True`. As fórmulas são retornadas como texto, sem interpretação.

### Corrigido

- O método `re_trat_viol_per` da classe `Restricoes` retornava registros `RegistroReTratViol` em vez de `RegistroReTratViolPer` e ignorava os filtros `estagio_inicio` e `estagio_fim`.

## [1.13.0] - 2026-07-31

### Adicionado

- Propriedades nomeadas para os registros `CI` e `CE` do `dadger`, como no registro `CT` (`numero_contrato`, `codigo_submercado`, `nome_contrato`, `estagio`, `limite_inferior`, `limite_superior`, `custo` e `fator_perdas`), e métodos `ci` e `ce` na classe `Dadger`, com filtros e suporte a `df=True`. O último campo do registro, antes sem nome, é o fator de perdas.

## [1.12.0] - 2026-07-24

### Adicionado

- Leitor do arquivo `mlt.dat` (classe `Mlt`), com as médias de longo termo (MLT) de cada posto por mês, em m³/s, na propriedade `valores`.
- Leitor do arquivo `renovaveis.csv` (classe `Renovaveis`), com os registros dos parques eólicos equivalentes (`PEECadastro`, `PEESubmercado`, `PEEConfiguracaoPeriodo`, `PEEPotenciaInstaladaPeriodo` e `PEEGeracaoPeriodoPatamarCenario`).

### Alterado

- Versão mínima de `cfinterface` elevada para `1.10.1`.

### Corrigido

- O registro `IA` do `dadger` não expunha os limites de intercâmbio por patamar, que `ia(df=True)` omitia. Adicionadas as propriedades `limite_de_para` e `limite_para_de`.
- O método `ue` do `Dadger` retornava os dados do registro `UH` em vez do registro `UE`.
- Os limites de intercâmbio do registro `IA` eram escritos sem casas decimais, o que arredondava valores fracionários. Passam a ser escritos com 2 casas decimais.

## [1.11.0] - 2026-06-09

### Adicionado

- Suporte ao formato do `hidr.dat` com os coeficientes dos polinômios cota-volume e cota-área em precisão dupla (registros de 832 bytes), pelo registro `RegistroUHEHidrF64`. A classe `Hidr` detecta o formato pelo tamanho do arquivo, e ele pode ser forçado com `version="f32"` ou `version="f64"`.
- Propriedade `tamanho_registro` e método `converte_tamanho_registro` na classe `Hidr`, para consultar e converter o formato.

## [1.10.0] - 2026-04-13

### Corrigido

- Precisão decimal insuficiente na escrita de campos de registros do `dadger`, que corrompia valores numa leitura seguida de escrita:
  - `PQ` (geração): de 0 para 4 casas decimais, no modo compacto; valores pequenos como `0.0563` eram escritos como `0`.
  - `LU` (limites): de 1 para 2 casas decimais (`860.55` era escrito como `860.5`).
  - `TX`, `VI`, `CI`, `CE`, `FP` e `AR`: de 0 para 3 casas decimais, como nos registros `FD` e `MP`.

### Modificado

- Versão mínima de `cfinterface` elevada para `1.10.0`, que traz o modo `compact` do `FloatField` (sem o zero à esquerda para `|valor| < 1`) e corrige a duplicação de registros no fallback de codificação da leitura.

## [1.9.0] - 2026-03-10

### Adicionado

- Documentação de arquitetura, FAQ e guia de desempenho (pt_BR)
- Blocos autosummary na referência de API para 41 classes do DECOMP e 2 de libs
- Arquivo `CONTRIBUTING.md` com instruções de desenvolvimento
- Workflow de release com publicação automática no PyPI via tag
- Hooks de pre-commit com ruff e mypy
- Suporte a Python 3.13 e 3.14 na matriz de CI

### Modificado

- Dependência cfinterface atualizada para `>=1.9.0`
- Dependência pandas atualizada para `>=3.0.0`
- Dependência numpy atualizada para `>=2.2.1`
- Versão mínima de Python alterada de 3.10 para 3.11
- Tipagem estrita mypy em todos os 97 arquivos fonte
- Tema da documentação migrado de RTD para Furo com suporte a dark mode
- CI reestruturado em 4 jobs paralelos (lint, typecheck, test, docs)
- Deploy da documentação migrado para GitHub Pages oficial
- README expandido com badges, exemplos e seções de contribuição
- CHANGELOG reformatado para o padrão Keep a Changelog

### Removido

- Suporte a Python 3.10

## [1.8.2] - 2026-02-04

### Modificado

- Dependência cfinterface fixada em `>=1.8,<=1.8.3` para compatibilidade com a versão atual

## [1.8.1] - 2026-02-04

### Modificado

- Aumento nas capacidade máximas de estágios (25) e subsistemas (15) para processamento

## [1.8.0] - 2026-02-02

### Modificado

- Atualiza processamento do `postos.dat` para suporte a python `>=3.13` e pandas `>=3.0.0`

## [1.7.3] - 2025-12-29

### Modificado

- Atualiza registro AC COTARE do `dadger.rvX` com maior precisão de dígitos significativos

## [1.7.2] - 2025-12-29

### Modificado

- Atualiza registro AC COTARE do `dadger.rvX` para utilizar notação científica com formatador 'D'

## [1.7.1] - 2025-01-22

### Modificado

- Atualiza requisitos mínimos de dependências: `numpy` reduzida para `>=2.0`

## [1.7.0] - 2025-01-10

### Adicionado

- Suporte à leitura do arquivo de saída `dec_eco_evap.csv`, `dec_eco_qlat.csv`, `dec_estatevap.csv`, `dec_estatfpha.rvX`, `dec_oper_evap.csv`, `dec_oper_rhesoft.csv`, `eco_fpha_.rvX`.

### Corrigido

- Correção no processamento do registro de alteração cadastral de potência efetiva (AC POTEFE) do arquivo `dadger.rvX`.
- Correção na expansão para DataFrame dos registros de duração dos patamares (DP) do arquivo `dadger.rvX`.
- Correção na leitura da versão do DECOMP nos arquivos de saída.
- Correção na leitura das probabilidades em casos deterministicos.

### Modificado

- Gestão do projeto através de arquivo `pyproject.toml` em substituição ao par `setup.py` + `requirements.txt`.
- Atualizado o suporte ao registro de intercâmbio (IA) do arquivo `dadger.rvX`.
- Dependência da cfinterface atualizada para v1.8.0.
- Descontinuado o uso do `pylama` como linter para garantir padrões PEP de código devido à falta de suporte em Python >= 3.12. Adoção do [ruff](https://github.com/astral-sh/ruff) em substituição.

## [1.6.0] - 2024-10-04

### Adicionado

- Suporte à leitura do arquivo de saída `avl_turb_max.csv`.
- Suporte à leitura dos arquivos de saída `oper_disp_usih.csv`, `oper_disp_usih_ree.csv` e`oper_disp_subm.csv`.

## [1.5.0] - 2024-08-16

### Adicionado

- Suporte à leitura do arquivo de saída `mapcut.rvX` [#35](https://github.com/rjmalves/idecomp/issues/35).
- Suporte à leitura e escrita do arquivo de saída `cortdeco.rvX`[#35](https://github.com/rjmalves/idecomp/issues/35).

### Modificado

- Dependência da cfinterface atualizada para v1.7.1.
- Simplifica a estrutura de armazenamento dos dados do arquivo `vazoes.rvX` permitindo alterações no número de cenários [#33](https://github.com/rjmalves/idecomp/issues/33).

## [1.4.0] - 2024-04-22

### Adicionado

- Novos dados em formatos das LIBS: restrições elétricas especiais.
- Adicionado suporte ao registro DA (desvios de água) do arquivo dadger.

### Modificado

- Dependência da cfinterface atualizada para v1.7.0.
- Uso de slots nas definições de componentes.

## [1.3.0] - 2024-02-23

### Adicionado

- Suporte à leitura do arquivo de saída `avl_cortesfpha_dec`.

### Modificado

- Padronização da nomenclatura da unidade de decisão do modelo como "estágio".
- Atualizado o número máximo de cenários lidos no arquivo relato para o máximo suportado pelo modelo.

## [1.2.0] - 2024-02-05

### Adicionado

- Suporte à leitura do arquivo de saída `dec_fcf_cortes_00N.rvX`.
- Suporte à leitura do arquivo de saída `oper_desvio_fpha.csv`.

## [1.1.1] - 2024-01-04

### Corrigido

- Fix na leitura do arquivo `vazoes.rvX` quando gerado por versões antigas do GEVAZP, onde o número de postos não fazia parte dos dados do arquivo.

## [1.1.0] - 2023-12-29

### Modificado

- Atualizada a modelagem dos registros do dadger sensíveis ao número de estágios para o máximo suportado pelo modelo (TI, VE).
- Atualizada a modelagem com propriedades para registros do dadger de manutenção e disponibilidade (MP, MT, FD).
- Atualizada na classe `Dadger` as propriedades para acesso aos registros atualizados (MP, MT, FD).

## [1.0.1] - 2023-12-21

### Corrigido

- Fix nas colunas o DataFrame de Volume Útil de Reservatórios do arquivo Relato

## [1.0.0] - 2023-12-21

### Adicionado

- Primeira major release
- Suporte à leitura e escrita todos os arquivos de entrada utilizados oficialmente no modelo DECOMP
- Suporte aos registros utilizados pelo polinômio de jusante em LIBS
- Adicionados registros VL, VA e VU ao dadger
- Registros do dadger com número de campos variáveis por patamar agora suportam o máximo do modelo DECOMP (5)

### Depreciado

- Métodos le_arquivo e escreve_arquivo deprecados

[Nao Publicado]: https://github.com/rjmalves/idecomp/compare/v1.22.0...HEAD
[1.22.0]: https://github.com/rjmalves/idecomp/compare/v1.21.0...v1.22.0
[1.21.0]: https://github.com/rjmalves/idecomp/compare/v1.20.0...v1.21.0
[1.20.0]: https://github.com/rjmalves/idecomp/compare/v1.19.0...v1.20.0
[1.19.0]: https://github.com/rjmalves/idecomp/compare/v1.18.3...v1.19.0
[1.18.3]: https://github.com/rjmalves/idecomp/compare/v1.18.2...v1.18.3
[1.18.2]: https://github.com/rjmalves/idecomp/compare/v1.18.1...v1.18.2
[1.18.1]: https://github.com/rjmalves/idecomp/compare/v1.18.0...v1.18.1
[1.18.0]: https://github.com/rjmalves/idecomp/compare/v1.17.1...v1.18.0
[1.17.1]: https://github.com/rjmalves/idecomp/compare/v1.17.0...v1.17.1
[1.17.0]: https://github.com/rjmalves/idecomp/compare/v1.16.0...v1.17.0
[1.16.0]: https://github.com/rjmalves/idecomp/compare/v1.15.1...v1.16.0
[1.15.1]: https://github.com/rjmalves/idecomp/compare/v1.15.0...v1.15.1
[1.15.0]: https://github.com/rjmalves/idecomp/compare/v1.14.2...v1.15.0
[1.14.2]: https://github.com/rjmalves/idecomp/compare/v1.14.1...v1.14.2
[1.14.1]: https://github.com/rjmalves/idecomp/compare/v1.14.0...v1.14.1
[1.14.0]: https://github.com/rjmalves/idecomp/compare/v1.13.0...v1.14.0
[1.13.0]: https://github.com/rjmalves/idecomp/compare/v1.12.0...v1.13.0
[1.12.0]: https://github.com/rjmalves/idecomp/compare/v1.11.0...v1.12.0
[1.11.0]: https://github.com/rjmalves/idecomp/compare/v1.10.0...v1.11.0
[1.10.0]: https://github.com/rjmalves/idecomp/compare/v1.9.0...v1.10.0
[1.9.0]: https://github.com/rjmalves/idecomp/compare/v1.8.2...v1.9.0
[1.8.2]: https://github.com/rjmalves/idecomp/compare/v1.8.1...v1.8.2
[1.8.1]: https://github.com/rjmalves/idecomp/compare/v1.8.0...v1.8.1
[1.8.0]: https://github.com/rjmalves/idecomp/compare/v1.7.3...v1.8.0
[1.7.3]: https://github.com/rjmalves/idecomp/compare/v1.7.2...v1.7.3
[1.7.2]: https://github.com/rjmalves/idecomp/compare/v1.7.1...v1.7.2
[1.7.1]: https://github.com/rjmalves/idecomp/compare/v1.7.0...v1.7.1
[1.7.0]: https://github.com/rjmalves/idecomp/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/rjmalves/idecomp/compare/v1.5.0...v1.6.0
[1.5.0]: https://github.com/rjmalves/idecomp/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/rjmalves/idecomp/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/rjmalves/idecomp/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/rjmalves/idecomp/compare/v1.1.1...v1.2.0
[1.1.1]: https://github.com/rjmalves/idecomp/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/rjmalves/idecomp/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/rjmalves/idecomp/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/rjmalves/idecomp/releases/tag/v1.0.0
