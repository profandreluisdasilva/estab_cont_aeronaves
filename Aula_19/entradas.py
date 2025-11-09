# -*- coding: utf-8 -*-
"""
Created on Mon Dec 12 11:12:22 2022

@author: ANDRÉ LUIS DA SILVA
"""
import numpy as np
# Função para cálculo de controles constantes
def controle_const(t,Ue,DU,tc):
    U=Ue
    if t>=tc[0]:
        U[0]=Ue[0]+DU[0]
    if t>=tc[1]:
        U[1]=Ue[1]+DU[1]
    if t>=tc[2]:
        U[2]=Ue[2]+DU[2]
    if t>=tc[3]:
        U[3]=Ue[3]+DU[3]    
    return U
# Função para cálculo de vento constante no SRC
def vento_SRC(t,UW,TW):
    Uw=np.array([0.0,0.0,0.0])
    if t>=TW[0]:
        Uw[0]=UW[0]
    if t>=TW[1]:
        Uw[1]=UW[1]
    if t>=TW[2]:
        Uw[2]=UW[2]    
    return Uw