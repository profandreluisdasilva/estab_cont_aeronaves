# -*- coding: utf-8 -*-
"""
Created on Mon Dec 12 11:42:29 2022

@author: ANDRÉ LUIS DA SILVA
"""
import numpy as np
from entradas import controle_const, vento_SRC
from dinamicaAviao import dinamicaAviao
# Função para solução numérica das equações diferenciais
def simula_resposta_nao_linear(t,X,*par):
    # Parametros passados pelo solver
    dpe,dee,dae,dre,ddp,dde,dda,ddr,tcp,tce,tca,tcr,uw,vw,ww,tu,tv,tw=par
    # Controle no equilibrio
    Ue=np.array([dpe,dee,dae,dre])
    # Variacao do controle
    DU=np.array([ddp,dde,dda,ddr])
    # Tempos de aplicação do controle
    tc=np.array([tcp,tce,tca,tcr])
    # Amplitudes da perturbação de vento
    UW=np.array([uw,vw,ww])
    # Tempos de aplicação do vento
    TW=np.array([tu,tv,tw])
    # Calcula o controle
    U=controle_const(t,Ue,DU,tc)
    # Calcula o vento
    Uw=vento_SRC(t,UW,TW)
    # Chama a dinamica
    Xp=dinamicaAviao(t,X,U,Uw)
    return Xp