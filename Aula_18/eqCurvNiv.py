import numpy as np
from dinamicaAviao import dinamicaAviao
from scipy.optimize import fsolve
import parametros
from modelo_ambiental import ISA
from modeloAerodinamico import modeloAerodinamico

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