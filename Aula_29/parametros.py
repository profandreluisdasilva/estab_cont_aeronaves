# -*- coding: utf-8 -*-
"""
Created on Fri Jan 27 11:58:43 2023

@author: ANDRÉ LUIS DA SILVA
"""
import numpy as np
# MÓDULO PARA COMPARTILHAR VARIÁVEIS GLOBAIS
# Classe com os parâmetros de aviões
from Modelos_Avioes import Param_Aviao
# Cria o objeto com parâmetros do avião
paraviao=Param_Aviao()
# Equilíbrio
XE=np.zeros(12)
UE=np.zeros(4)
# Matrizes do modelo linear
A=np.zeros([12,12])
B=np.zeros([12,4])
BW=np.zeros([12,3])
FE=np.zeros([12,1])
# Variáveis globais para variação paramétrica
# VAR=0: sem variações
    # VAR=1: varia Cma
    # VAR=2: varia Cnb
    # VAR=3: varia Ixx
    # VAR=4: varia Iyy
    # VAR=5: varia Izz
# VAL: fração de variação do parâmetro. novo = valor*original
VAR=0
VAL=1