# -*- coding: utf-8 -*-
"""
Created on Mon Nov 21 14:51:27 2022

@author: taura
"""

# Script para testar os calculos
# Escolhe o avião
from Modelos_Avioes import parametros_aviao_conceitual
# Módulo de variáveis globais
import parametros
# Importações genéricas
import numpy as np
# Importação de sub rotinas
from dinamicaAviao import dinamicaAviao
#
# Cria um objeto com os parâmetros do avião
param=parametros_aviao_conceitual()
# Passa os parâmetros para o módulo de variáveis globais
parametros.paraviao=param
#global tm,am,bm
#tm=0.0;am=0.0;bm=0.0;
X=np.array([200,0,0,0,0,0,0,0,0,0,0,10000])
U=np.array([0.2,0.02,0,0])
Uw=np.array([0,0,0])
Xp=dinamicaAviao(0,X,U,Uw)
print(Xp)