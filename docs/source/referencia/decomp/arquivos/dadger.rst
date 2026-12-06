.. _dadger:

=============================================
Dados gerais (dadger.rvX)
=============================================

.. currentmodule:: idecomp.decomp.dadger


As informações de entrada gerais do DECOMP, localizadas no arquivo geralmente denominado
dadger.rvX, onde X varia de 0 a 4, são armazenadas na classe:

.. autoclass:: Dadger
   :members:


.. currentmodule:: idecomp.decomp.modelos.dadger


As informações existentes em cada um dos registros são armazenadas em modelos próprios
para cada um. Os registros suportados até o momento são os utilizados nos estudos oficiais
de operação:

.. autoclass:: TE
   :members:

.. autoclass:: SB
   :members:

.. autoclass:: UH
   :members:

.. autoclass:: CT
   :members:

.. autoclass:: UE
   :members:

.. autoclass:: DP
   :members:

.. autoclass:: PQ
   :members:

.. autoclass:: CD
   :members:

.. autoclass:: RI
   :members:

.. autoclass:: IA
   :members:

.. autoclass:: TX
   :members:

.. autoclass:: GP
   :members:

.. autoclass:: NI
   :members:

.. autoclass:: DT
   :members:

.. autoclass:: MP
   :members:

.. autoclass:: MT
   :members:

.. autoclass:: FD
   :members:

.. autoclass:: VE
   :members:

.. autoclass:: VM
   :members:

.. autoclass:: DF
   :members:

.. autoclass:: RE
   :members:

.. autoclass:: LU
   :members:

.. autoclass:: FU
   :members:

.. autoclass:: FT
   :members:

.. autoclass:: FI
   :members:

.. autoclass:: FE
   :members:

.. autoclass:: VI
   :members:

.. autoclass:: IR
   :members:

.. autoclass:: CI
   :members:

.. autoclass:: CE
   :members:

.. autoclass:: FC
   :members:

.. autoclass:: EA
   :members:

.. autoclass:: ES
   :members:

.. autoclass:: QI
   :members:

.. autoclass:: RT
   :members:

.. autoclass:: TI
   :members:

.. autoclass:: FP
   :members:

.. autoclass:: RQ
   :members:

.. autoclass:: EZ
   :members:

.. autoclass:: HV
   :members:

.. autoclass:: LV
   :members:

.. autoclass:: CV
   :members:

.. autoclass:: HQ
   :members:

.. autoclass:: LQ
   :members:

.. autoclass:: CQ
   :members:

.. autoclass:: HA
   :members:

.. autoclass:: LA
   :members:

.. autoclass:: CA
   :members:

.. autoclass:: AR
   :members:

.. autoclass:: EV
   :members:

.. autoclass:: FJ
   :members:

.. autoclass:: HE
   :members:

.. autoclass:: CM
   :members:

.. autoclass:: PD
   :members:

.. autoclass:: PU
   :members:

.. autoclass:: RC
   :members:

.. autoclass:: PE
   :members:

.. autoclass:: TS
   :members:

.. autoclass:: PV
   :members:

.. autoclass:: CX
   :members:

.. autoclass:: FA
   :members:

.. autoclass:: VT
   :members:

.. autoclass:: CS
   :members:

.. autoclass:: VL
   :members:

.. autoclass:: VA
   :members:

.. autoclass:: VU
   :members:

.. autoclass:: DA
   :members:

.. autoclass:: ACNUMPOS
   :members:

.. autoclass:: ACNUMJUS
   :members:

.. autoclass:: ACDESVIO
   :members:

.. autoclass:: ACVOLMIN
   :members:

.. autoclass:: ACVOLMAX
   :members:

.. autoclass:: ACCOTVOL
   :members:

.. autoclass:: ACCOTARE
   :members:

.. autoclass:: ACPROESP
   :members:

.. autoclass:: ACPERHID
   :members:

.. autoclass:: ACNCHAVE
   :members:

.. autoclass:: ACCOTVAZ
   :members:

.. autoclass:: ACCOFEVA
   :members:

.. autoclass:: ACNUMCON
   :members:

.. autoclass:: ACNUMMAQ
   :members:

.. autoclass:: ACPOTEFE
   :members:

.. autoclass:: ACALTEFE
   :members:

.. autoclass:: ACVAZEFE
   :members:

.. autoclass:: ACJUSMED
   :members:

.. autoclass:: ACVERTJU
   :members:

.. autoclass:: ACVAZMIN
   :members:

.. autoclass:: ACTIPERH
   :members:

.. autoclass:: ACJUSENA
   :members:

.. autoclass:: ACVSVERT
   :members:

.. autoclass:: ACVMDESV
   :members:

.. autoclass:: ACNPOSNW
   :members:


.. currentmodule:: idecomp.decomp.modelos.dadger_manual


O leiaute dos registros no Manual do Usuário do DECOMP, usado pelo método
:meth:`~idecomp.decomp.dadger.Dadger.compara_leitura_decomp`, está no módulo
``idecomp.decomp.modelos.dadger_manual``:

.. autoclass:: CampoManual
   :members: le

.. autoclass:: DiferencaLeitura

.. autodata:: CAMPOS
   :no-value:

.. autodata:: EXTENSOES
   :no-value:

.. autofunction:: compara_linhas
