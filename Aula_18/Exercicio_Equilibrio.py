# -*- coding: utf-8 -*-
"""
Created on Wed Oct  5 17:22:57 2022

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
from eqRetNiv import eqRetNiv
from eqPlaVert import eqPlaVert
from eqPullUp import eqPullUp
from eqCurvNiv import eqCurvNiv
#
# Cria um objeto com os parâmetros do avião
param=parametros_aviao_conceitual()
# Passa os parâmetros para o módulo de variáveis globais
parametros.paraviao=param
#
# Cálculo de equilíbrio em voo reto e nivelado
Ve = 150 # m/s
He= 5000 # m
Xe,Ue=eqRetNiv(Ve,He)
np.set_printoptions(precision=3)
print("Equilíbrio em voo reto e nivelado\n")
print("Vetor de estado no equilibrio")
print("Xe = ",Xe)
print("Vetor de controle no equilibrio")
print("Ue = ",Ue)
alphae=np.arctan2(Xe[2],Xe[0])
print("Angulo de ataque no equilibrio: %f °" % (alphae*180/np.pi))
print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
# Calculo de equilibrio em voo permanente no plano vertical
Hp=2    #  m/s
Xe,Ue,Hpe,gamae=eqPlaVert(Ve,He,Hp)
np.set_printoptions(precision=3)
print("\n Equilíbrio em voo permanente no plano vertical \n")
print("Vetor de estado no equilibrio")
print("Xe = ",Xe)
print("Vetor de controle no equilibrio")
print("Ue = ",Ue)
alphae=np.arctan2(Xe[2],Xe[0])
print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
print("Razao de subida no equilibrio: %f m/s" % (Hpe))
print("Angulo de trajetoria no equilibrio: %f°" % (gamae*180/np.pi))
# Calculo de equilibrio em manobra permanente no plano vertical
gama0=0
nz=1.4
Xe,Ue,gamap,Xp,f=eqPullUp(Ve,He,gama0,nz)
np.set_printoptions(precision=3)
print("\n Equilíbrio em voo de manobra no plano vertical \n")
print("Vetor de estado no equilibrio")
print("Xe = ",Xe)
print("Vetor de controle no equilibrio")
print("Ue = ",Ue)
alphae=np.arctan2(Xe[2],Xe[0])
print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
print("Taxa de variacao do angulo de trajetoria: %f °/s" % (gamap*180/np.pi))
# Calculo de equilibrio em curva permanente nivelada
gama0=0
betae=0
ny=1.1
Xe,Ue,psip=eqCurvNiv(Ve,He,betae,ny)
np.set_printoptions(precision=3)
print("\n Equilíbrio em voo em curva permanente nivelada \n")
print("Vetor de estado no equilibrio")
print("Xe = ",Xe)
print("Vetor de controle no equilibrio")
print("Ue = ",Ue)
alphae=np.arctan2(Xe[2],Xe[0])
print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
print("Angulo de deflexao dos ailerons no equilibrio: %f°" % (Ue[2]*180/np.pi))
print("Angulo de deflexao do leme no equilibrio: %f°" % (Ue[3]*180/np.pi))
print("Taxa de variacao do angulo de guinada: %f °/s" % (psip*180/np.pi))