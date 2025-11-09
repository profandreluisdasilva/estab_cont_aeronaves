import numpy as np
from dinamicaAviao import dinamicaAviao
from scipy.optimize import fsolve
import parametros
from modelo_ambiental import ISA
from modeloAerodinamico import modeloAerodinamico

## Função objetivo para cálculo da solução do sistema de equações
# de equilibrio do voo permanente no plano vertical  
def obj_pu(z,*dados): 
    ## Recebimento de parametros
    VE, HE, GAMA0, NZ=dados
    # Obtém objeto de parâmetros de avião a partir do módulo de variáveis globais
    param=parametros.paraviao
    m=param.m;g=param.g;
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z=[w,  p, q, r, deltap, deltae, deltaa, deltar]'
    # X=[u v w p q r phi theta psi x0 y0 H]'
    u=np.sqrt(abs(VE**2-z[0]**2))    # u=sqrt(V^2-v^2-w^2)
    alpha=np.arctan2(z[0],u)
    Xe = np.array([u,0,z[0],z[1],z[2],z[3],0,GAMA0+alpha,0,0,0,HE])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[4],z[5],z[6],z[7]])
    # Calcula a função de estado (derivadas das variaveis de estado)
    Uw=np.array([0,0,0])
    Xp = dinamicaAviao(0,Xe,Ue,Uw)
    # Manobra permanente no plano vertical: o objetivo eh obter as derivadas da 
    # velocidade total, velocidade lateral, velocidades de rotacao e angulos de
    # Euler iguais a zero, adquirir o fator de carga normal desejado, e 
    # satisfazer uma condicao de voo no plano vertical
    f = np.array([Xp[0]*Xe[0]+Xp[1]*Xe[1]+Xp[2]*Xe[2],
                  Xp[1],Xp[3],Xp[4],Xp[5],Xp[6],Xp[2]+g*(NZ-1),
                  Xp[7]-g*(NZ-1)/VE])
    return f

def eqPullUp(Ve,H0,gama0,nz): 
# Função para calcular o equilíbrio em manobra pull up estacionaria
# Entradas:
# Ve (m/s): Velocidade de equilíbrio
# H0 (m): altitude no calculo de equilibrio
# gama0 (rad): angulo de trajetoria no local do arco onde se desejada
# calcular o equilibrio
# nz (-): fator de carga normal
# Saidas:
# Xe: vetor de estado no equilibrio
# Ue: vetor de controle no equilibrio
# gamap: taxa de variacao do angulo de trajetoria na manobra pull up
#
# Variáveis independentes: Ve, H0, gama0
# Condicoes de contorno: phi=beta=0, fator de carga normal igual ao
# fornecido
# Variáveis ignoráveis: x0, y0, psi
# Incógnitas: alpha,  p, q, r, deltap, deltae, deltaa, deltar
##
    # Passagem de parâmetros para a função objetivo
    dados = (Ve,H0,gama0,nz)
    # Chute inicial para as incógnitas
    # z=[w     p q r      deltap deltae     deltaa  deltar]'
    z = np.array([3,0,0,0,0.5,-np.pi/180,0,0])
    # Chamada da funcao de solucao de sistema de equacoes
    sol = fsolve(obj_pu,z,args=dados,full_output=1)
    z=sol[0]
    ## Resultado
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z = [w,  p, q, r, deltap, deltae, deltaa, deltar]'
    # X=[u v w p    q     r      phi theta psi  x0 y0 H]'
    u=np.sqrt(Ve**2-z[0]**2)    # u=sqrt(V^2-v^2-w^2)
    alpha=np.arctan2(z[0],u)
    Xe = np.array([u,0,z[0],z[1],z[2],z[3],0,gama0+alpha,0,0,0,H0])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[4],z[5],z[6],z[7]])
    # Taxa de variacao do angulo de trajetoria
    Uw=np.array([0,0,0])
    Xp=dinamicaAviao(0,Xe,Ue,Uw);
    ap=(Xp[2]*Xe[0]-Xe[2]*Xp[0])/(Xe[0]**2+Xe[2]**2)
    gamap=Xp[7]-ap;
    # Valor da função objetivo
    f=sol[1]['fvec']
    return Xe,Ue,gamap,Xp,f