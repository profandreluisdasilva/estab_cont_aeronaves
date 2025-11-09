import numpy as np
from dinamicaAviao import dinamicaAviao
from scipy.optimize import fsolve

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