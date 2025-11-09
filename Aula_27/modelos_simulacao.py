# -*- coding: utf-8 -*-
"""
Created on Mon Dec 12 11:42:29 2022

@author: ANDRÉ LUIS DA SILVA
"""
import numpy as np
from entradas import controle_const, vento_SRC
from dinamicaAviao import dinamicaAviao
import parametros
#
# Função para solução numérica das equações diferenciais
def simula_resposta_nao_linear(t,X,*par):
    # Parametros passados pelo solver
    ddp,dde,dda,ddr,tcp,tce,tca,tcr,uw,vw,ww,tu,tv,tw=par
    # Controle no equilibrio
    Ue=np.array(parametros.UE)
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
#
# Funcao linear para simular o aviao. Sintaxe compativel com o solver
def simula_resposta_linear(t,x,*par):
    # Parametros passados pelo solver
    ddp,dde,dda,ddr,tcp,tce,tca,tcr,uw,vw,ww,tu,tv,tw=par
    # Controle no equilibrio
    Ue=np.array(parametros.UE)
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
    # Matrizes
    A=np.array(parametros.A);B=np.array(parametros.B)
    Bw=np.array(parametros.BW);fe=np.array(parametros.FE);
    # Incrementos
    u=U-Ue
    # print("u = ",u);print("Uw = ",Uw);print("fe = ",fe)
    # print("A = ",A);print("B = ",B);print("Bw = ",Bw)
    # Calcula a dinâmica linear
    xp = fe+A@x+B@u+Bw@Uw
    return xp