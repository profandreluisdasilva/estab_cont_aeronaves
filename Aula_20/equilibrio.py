import numpy as np
from dinamicaAviao import dinamicaAviao
from scipy.optimize import fsolve
import parametros
from modelo_ambiental import ISA
from modeloAerodinamico import modeloAerodinamico
#
## Função objetivo para cálculo da solução do sistema de equações
# de equilibrio do voo reto e nivelado  
def obj_vrn(z,*dados): 
    ## Recebimento de parametros
    VE,HE=dados
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z=[w,  p, q, r, theta, deltap, deltae, deltaa, deltar]'
    # X=[u v w p q r phi theta psi x0 y0 H]'
    u=np.sqrt(VE**2-z[0]**2)    # u=sqrt(V^2-v^2-w^2)
    Xe = np.array([u,0,z[0],z[1],z[2],z[3],0,z[4],0,0,0,HE])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[5],z[6],z[7],z[8]])
    # Calcula a função de estado (derivadas das variaveis de estado)
    Uw=np.array([0,0,0])
    Xp = dinamicaAviao(0,Xe,Ue,Uw)
    # Voo reto e nivelado: o objetivo eh obter todas as derivadas iguais a
    # zero, menos das variaveis ignoraveis 
    f = np.array([Xp[0],Xp[1],Xp[2],Xp[3],Xp[4],Xp[5],Xp[6],Xp[7],Xp[11]])
    return f

def eqRetNiv(Ve,He): 
# Função para calcular o equilíbrio em voo reto e nivelado
# Entradas:
# Ve (m/s): Velocidade de equilíbrio
# He (m): altitude de equilíbrio
# Saidas:
# Xe: vetor de estado no equilibrio
# Ue: vetor de controle no equilibrio   
# Variáveis independentes: Ve, He
# Condicoes de contorno: phi=beta=0
# Variáveis ignoráveis: x0, y0, psi
# Incógnitas: w,  p, q, r, theta, deltap, deltae, deltaa, deltar 
##
    # Passagem de parâmetros para a função objetivo
    dados = (Ve,He)
    # Chute inicial para as incógnitas
    # z=[w     p q r theta      deltap deltae     deltaa  deltar]'
    z = np.array([1,0,0,0,np.pi/180,0.5,-np.pi/180,0,0])
    # Chamada da funcao de solucao de sistema de equacoes
    z = fsolve(obj_vrn,z,args=dados)
    ## Resultado
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z = [w,  p, q, r, theta, deltap, deltae, deltaa, deltar]'
    # X=[u v w p    q     r      phi theta psi  x0 y0 H]'
    u=np.sqrt(Ve**2-z[0]**2)    # u=sqrt(V^2-v^2-w^2)
    Xe = np.array([u,0,z[0],z[1],z[2],z[3],0,z[4],0,0,0,He])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[5],z[6],z[7],z[8]])
    return Xe,Ue
#
## Função objetivo para cálculo da solução do sistema de equações
# de equilibrio do voo permanente no plano vertical  
def obj_vppv(z,*dados): 
    ## Recebimento de parametros
    VE,HE,HP=dados
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z=[w,  p, q, r, theta, deltap, deltae, deltaa, deltar]'
    # X=[u v w p q r phi theta psi x0 y0 H]'
    u=np.sqrt(VE**2-z[0]**2)    # u=sqrt(V^2-v^2-w^2)
    Xe = np.array([u,0,z[0],z[1],z[2],z[3],0,z[4],0,0,0,HE])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[5],z[6],z[7],z[8]])
    # Calcula a função de estado (derivadas das variaveis de estado)
    Uw=np.array([0,0,0])
    Xp = dinamicaAviao(0,Xe,Ue,Uw)
    # Voo permanente no plano vertical: o objetivo eh obter as derivadas das 8
    # primeiras variáveis de estado iguais a zero, a da altitude igual a razao
    # de subida desejada
    f = np.array([Xp[0],Xp[1],Xp[2],Xp[3],Xp[4],Xp[5],Xp[6],Xp[7],Xp[11]-HP])
    return f

def eqPlaVert(Ve,H0,Hp): 
# Função para calcular o equilíbrio em voo permanente no plano vertical
# Entradas:
# Ve (m/s): Velocidade de equilíbrio
# H0 (m): altitude inicial
# Hp(m/s): Razao de subida desejada
# Saidas:
# Xe: vetor de estado no equilibrio
# Ue: vetor de controle no equilibrio
# Hpe (m/s): razao de subida no equilibrio
# gamae (rad): angulo de trajetoria no equilibrio
#
# Variáveis independentes: Ve, H0, Hp
# Condicoes de contorno: phi=beta=0, derivada da altitude igual a razao de
# subida fornecida
# Variáveis ignoráveis: x0, y0, psi
# Incógnitas: w,  p, q, r, theta, deltap, deltae, deltaa, deltar
##
    # Passagem de parâmetros para a função objetivo
    dados = (Ve,H0,Hp)
    # Chute inicial para as incógnitas
    # z=[w     p q r theta      deltap deltae     deltaa  deltar]'
    z = np.array([1,0,0,0,np.pi/180,0.5,-np.pi/180,0,0])
    # Chamada da funcao de solucao de sistema de equacoes
    z = fsolve(obj_vppv,z,args=dados)
    ## Resultado
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z = [w,  p, q, r, theta, deltap, deltae, deltaa, deltar]'
    # X=[u v w p    q     r      phi theta psi  x0 y0 H]'
    u=np.sqrt(Ve**2-z[0]**2)    # u=sqrt(V^2-v^2-w^2)
    Xe = np.array([u,0,z[0],z[1],z[2],z[3],0,z[4],0,0,0,H0])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[5],z[6],z[7],z[8]])
    # Razao de subida e angulo de trajetoria no equilibrio
    Uw=np.array([0,0,0])
    Xp=dinamicaAviao(0,Xe,Ue,Uw);
    Hpe=Xp[11];
    alphae=np.arctan2(Xe[2],Xe[0])
    gamae=Xe[7]-alphae;
    return Xe,Ue,Hpe,gamae
#
## Função objetivo para cálculo da solução do sistema de equações
# equilibrio da curva permanente com altitude constante  
def obj_vcn(z,*dados): 
    ## Recebimento de parametros
    VE,HE,BETAE,NY=dados
    # Obtém objeto de parâmetros de avião a partir do módulo de variáveis globais
    param=parametros.paraviao
    m=param.m;g=param.g;
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z=[w,  p, q, r, phi, theta, deltap, deltae, deltaa, deltar]'
    # X=[u v w p q r phi theta psi x0 y0 H]'
    u=np.sqrt(VE**2-z[0]**2)    # u=sqrt(V^2-v^2-w^2)
    Xe = np.array([u,VE*np.sin(BETAE),z[0],z[1],z[2],z[3],z[4],z[5],0,0,0,HE])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[6],z[7],z[8],z[9]])
    # Calcula a função de estado (derivadas das variaveis de estado)
    Uw=np.array([0,0,0])
    Xp = dinamicaAviao(0,Xe,Ue,Uw)
    # Calcula a forca de sustentacao
    __,_,rho,_,_,_ = ISA(HE,0)
    alpha=np.arctan2(z[0],u)
    L,_,_,_,_,_ = modeloAerodinamico(VE,rho,alpha,BETAE,Xe[3],Xe[4],Xe[5],
                                     Ue[1],Ue[2],Ue[3],0,0)
    # Voo em curva nivelada: o objetivo eh obter todas as derivadas iguais a
    # zero e o fator de carga lateral especificado 
    f = np.array([Xp[0],Xp[1],Xp[2],Xp[3],Xp[4],Xp[5],Xp[6],Xp[7],Xp[11],
                 NY-L/(m*g)])
    return f

def eqCurvNiv(Ve,He,betae,ny): 
# Função para calcular o equilíbrio em curva nivelada permanente
# Entradas:
# Ve (m/s): Velocidade de equilíbrio
# He (m): Altitude de equilíbrio
# betae (rad): angulo de derrapagem de equilibrio
# ny (-): fator de carga lateral
# Saidas:
# Xe: vetor de estado no equilibrio
# Ue: vetor de controle no equilibrio
# psip: taxa de curva no equilibrio
#
# Variáveis independentes: Ve, He, betae
# Condicoes de contorno: fator de carga lateral igual ao fornecido
# Variáveis ignoráveis: x0, y0, psi
# Incógnitas: alpha,  p, q, r, phi, theta, deltap, deltae, deltaa, deltar
##
    # Passagem de parâmetros para a função objetivo
    dados = (Ve,He,betae,ny)
    # Chute inicial para as incógnitas
    # z=[w     p q r phi theta      deltap deltae     deltaa  deltar]'
    z = np.array([1,np.pi/180,np.pi/180,np.pi/180,10*np.pi/180,np.pi/180,
                  0.5,-np.pi/180,np.pi/180,np.pi/180])
    # Chamada da funcao de solucao de sistema de equacoes
    z = fsolve(obj_vcn,z,args=dados)
    ## Resultado
    # Montagem dos vetores de estado e controle a partir das incognitas,
    # parametros fornecidos e condicoes de contorno
    # z = [w,  p, q, r, theta, deltap, deltae, deltaa, deltar]'
    # X=[u v w p    q     r      phi theta psi  x0 y0 H]'
    u=np.sqrt(Ve**2-z[0]**2)    # u=sqrt(V^2-v^2-w^2)
    Xe = np.array([u,Ve*np.sin(betae),z[0],z[1],z[2],z[3],z[4],z[5],0,0,0,He])
    # U=[deltap deltae deltaa deltar]
    Ue = np.array([z[6],z[7],z[8],z[9]])
    # Taxa de variacao do angulo de guinada (taxa de curva)
    Uw=np.array([0,0,0])
    Xp=dinamicaAviao(0,Xe,Ue,Uw);
    psip=Xp[8];
    return Xe,Ue,psip
#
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
    return Xe,Ue,gamap