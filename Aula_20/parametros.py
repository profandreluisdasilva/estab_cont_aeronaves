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