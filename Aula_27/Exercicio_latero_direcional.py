# Script para testar os calculos
# Escolhe o avião
from Modelos_Avioes import parametros_aviao_conceitual
# Módulo de variáveis globais
import parametros
# Rotinas de mecanica de voo
from equilibrio import eqRetNiv,eqPlaVert,eqPullUp,eqCurvNiv
from linearizar import linearizar
# Importações genéricas
import numpy as np
import matplotlib.pyplot as plt
# Toolbox de controle
from control.matlab import *
# Função para imprimir matriz de funções de transferência no formato de zero, pólo e ganho
def print_zpk(ft):
    # Entrada: objeto LTI de matriz de funções de transferência
    for j in range(ft.ninputs):
        for i in range(ft.noutputs):
            print("Saída %d, Entrada %d, :" % (i+1,j+1))
            pp=poles(ft[i,j])
            zz=zeros(ft[i,j])
            gg=dcgain(ft[i,j])
            nnp=np.size(pp);nnz=np.size(zz) # Número de pólos e zeros
            # Imprime o numerador
            print("%0.2e" % gg,end="")
            for k in range(nnz):
                if zz[k].imag!=0:
                    if -zz[k].real>=0:
                        if -zz[k].imag>=0:
                            print("(s+%0.2e+%0.2ei)" % (-zz[k].real,-zz[k].imag),end="")
                        else:
                            print("(s+%0.2e%0.2ei)" % (-zz[k].real,-zz[k].imag),end="")
                    else:
                        if -zz[k].imag>=0:
                            print("(s%0.2e+%0.2ei)" % (-zz[k].real,-zz[k].imag),end="")
                        else:
                            print("(s%0.2e%0.2ei)" % (-zz[k].real,-zz[k].imag),end="")
                else:
                    if -zz[k].real>=0:
                        print("(s+%0.2e)" % -zz[k].real,end="")
                    else:
                        print("(s%0.2e)" % -zz[k].real,end="")               
            print("\n")    
            # Imprime a barra de divisão
            for k in range(18*nnp):
                print("-",end="")
            print("\n")
            # Imprime o denominador
            for k in range(nnp):
                if pp[k].imag!=0:
                    if -pp[k].real>=0:
                        if -pp[k].imag>=0:
                            print("(s+%0.2e+%0.2ei)" % (-pp[k].real,-pp[k].imag),end="")
                        else:
                            print("(s+%0.2e%0.2ei)" % (-pp[k].real,-pp[k].imag),end="")    
                    else:
                        if -pp[k].imag>=0:
                            print("(s%0.2e+%0.2ei)" % (-pp[k].real,-pp[k].imag),end="")
                        else:
                            print("(s%0.2e%0.2ei)" % (-pp[k].real,-pp[k].imag),end="")
                else:
                    if -pp[k].real>=0:
                        print("(s+%0.2e)" % -pp[k].real,end="")
                    else:
                        print("(s%0.2e)" % -pp[k].real,end="")               
            print("\n")
# FIM DA DECLARAÇÃO DA FUNÇÃO
#
# Cria um objeto com os parâmetros do avião
param=parametros_aviao_conceitual()
# Passa os parâmetros para o módulo de variáveis globais
parametros.paraviao=param
#    
# Definições de impressão na tela
np.set_printoptions(linewidth=np.inf,formatter={'float': '{: 0.6f}'.format})
#
# Entrada de dados:
print("Opções do cálculo de equilíbrio:\n \n 1: voo reto e nivelado\n 2: voo permanente no plano vertical\n"+
      " 3: pull up/push-over\n 4: curva nivelada permanente")
optEq=int(input("Digite o número referente a sua escolha: "))
Ve = float(input("Digite a velocidade no equilíbrio (m/s): "))
He = float(input("Digite a altitude no equilíbrio (m): "))
if optEq==1:
    print("\n Equilibrio com voo reto e nivelado")
    Xe,Ue=eqRetNiv(Ve,He)
    print("\n Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue)
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f °" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
elif optEq==2:
    print("\n Equilibrio com voo permanente no plano vertical")
    Hp = float(input("Digite a razão de subida desejada (m/s): "))
    Xe,Ue,Hpe,gamae=eqPlaVert(Ve,He,Hp)
    print("\n Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue);
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
    print("Razao de subida no equilibrio: %f m/s" % (Hpe))
    print("Angulo de trajetoria no equilibrio: %f°" % (gamae*180/np.pi))
elif optEq==3:
    print("\n Equilibrio com manobra permanente no plano vertical")
    gama0 = float(input("Digite o ângulo de trajetória no equilíbrio (graus): "))
    gama0=gama0*np.pi/180
    nz = float(input("Digite o fator de carga normal desejado (adm): "))
    Xe,Ue,gamap=eqPullUp(Ve,He,gama0,nz)
    print("\n Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue);
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
    print("Taxa de variação do angulo de trajetoria no equilibrio: %f°/s" % (gamap*180/np.pi))
else:
    print("\n Equilibrio em curva permanente")
    betae = float(input("Digite o ângulo de derrapagem (graus): "))
    betae=betae*np.pi/180
    ny=float(input("Digite o fator de carga lateral desejado (adm): "))
    Xe,Ue,psip=eqCurvNiv(Ve,He,betae,ny)
    print("\n Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue);
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
    print("Angulo de deflexao dos ailerons no equilibrio: %f°" % (Ue[2]*180/np.pi))
    print("Angulo de deflexao do leme no equilibrio: %f°" % (Ue[3]*180/np.pi))
    print("Taxa de variação do angulo de guinada no equilibrio: %f°/s" % (psip*180/np.pi))
#
# Linearizacao
A,B,Bw,fe = linearizar(Xe,Ue)
# Salva as variaveis globais
parametros.XE=Xe;parametros.UE=Ue
parametros.A=A;parametros.B=B;parametros.BW=Bw;parametros.FE=fe
#
# Matriz de transformacao de estado
# X = [u v w p q r phi theta psi x0 y0 H]'
# X2 = [u w q theta H beta p r phi psi x0 y0]'
# X2=T.X
T=np.zeros((12,12))
T[0,0]=1;T[1,2]=1;T[2,4]=1;T[3,7]=1;T[4,11]=1;
T[5,1]=1;T[6,3]=1;T[7,5]=1;T[8,6]=1;
T[9,8]=1;T[10,9]=1;T[11,10]=1;
# Matriz de transformacao do vetor de vento
Tw=np.array([[1,0,0],[0,0,1],[0,1,0]])
#
# Matrizes para o novo vetor de estado e do vento
A2=T@A@np.linalg.inv(T)
B2=T@B
Bw2=T@Bw@np.linalg.inv(Tw)
# Separacao das dinamicas longitudinal e latero direcional
Al=A2[0:5,0:5];Bl=B2[0:5,0:2];Bwl=Bw2[0:5,0:2]
Ald=A2[5:9,5:9];Bld=B2[5:9,2:4];Bwld=Bw2[5:9,2:3]
# Autovalores
eigval6dof,_=np.linalg.eig(A) # Dinâmica completa
eigval6dof=np.array(eigval6dof)
eigvallatdir,_=np.linalg.eig(Ald)
eigvallatdir=np.array(eigvallatdir)
#
# MODELOS REDUZIDOS DE ROLAMENTO PURO, ESPIRAL E DUTCH ROLL
#
# Converter do SRC para o SRA
# Converte de xc=[Dv Dp Dr Dphi] para xa=[Dbeta Dp Dr Dphi]
# Matriz de Conversao xa = M.xc
M=np.array([[1/Ve, 0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
# Matrizes convertidas - Vetor de estado no SRA
Aa=M@Ald@np.linalg.inv(M)
Ba=M@Bld
#
# Matrizes A e B de rolamento puro
Arp=np.array([[Aa[1,1]]])
Brp=np.array([[Ba[1,0]]])
lamb_rp,v = np.linalg.eig(Arp)
lamb_rp=np.array(lamb_rp)
#
# Matrizes A e B de dutch roll
Adr=np.array([[Aa[0,0], Aa[0,2]],
              [Aa[2,0], Aa[2,2]]])        
Bdr=np.array([[Ba[0,1]],
              [Ba[2,1]]])
lamb_dr,v=np.linalg.eig(Adr)
lamb_dr=np.array(lamb_dr)
#
# Matrizes A e B do espiral
# Submatrizes
Afbpr=np.array([[Aa[3,0], Aa[3,1], Aa[3,2]]])
Abprbpr=np.array([[Aa[0,0], Aa[0,1],Aa[0,2]],
                  [Aa[1,0], Aa[1,1],Aa[1,2]],
                  [Aa[2,0], Aa[2,1],Aa[2,2]]])        
Abprf=np.array([[Aa[0,3]],
                [Aa[1,3]],
                [Aa[2,3]]])
Bbpr=np.array([[Ba[0,1]],
               [Ba[1,1]],
               [Ba[2,1]]])
# Matrizes A e B da dinamica espiral
Aphi=Aa[3,3]-Afbpr@np.linalg.inv(Abprbpr)@Abprf
Bphi=Ba[3,1]-Afbpr@np.linalg.inv(Abprbpr)@Bbpr   
lamb_esp,v=np.linalg.eig(Aphi)
lamb_esp=np.array(lamb_esp)
#
# Saídas
# Imprime as matrizes
print("\n Matrizes da dinamica linearizada: ")
print("\n A =\n ",A)
print("\n B = \n",B)
print("\n Bw = \n",Bw)
print("\n fe = \n",fe)
print("\n Modelo com as variáveis de estado reordenadas")
print("\n Matrizes para o novo vetor de estado e de vento")
print("\n A = \n",A2)
print("\n B = \n",B2)
print("\n Bw = \n",Bw2)
print("\n Desacoplamento das dinâmicas longitudinal e látero direcional")
print("\n Matrizes da dinamica latero direcional")
print("\n Ald = \n",Ald)
print("\n Bld = \n",Bld)
print("\n Bwld = \n",Bwld)
print("Matrizes da dinâmica látero direcional no SRA")
print("\n A = \n",Aa)
print("\n B = \n",Ba)
print("Matrizes do rolamento puro")
print("\n Apc = \n",Arp)
print("\n Bpc = \n",Brp)
print("Matrizes do dutch roll:")
print("\n Apl = \n",Adr)
print("\n Bpl = \n",Bdr)
print("Matrizes do espiral:")
print("\n Apl = \n",Aphi)
print("\n Bpl = \n",Bphi)
# Imprime os autovalores
np.set_printoptions(formatter={'complex_kind': lambda x: f"{x.real:.4f}+{x.imag:.4f}j"})
print("\n Estudo da dinâmica da aeronave a partir dos autovalores")
print("\n Autovalores da matriz de dinâmica de 6 graus de liberdade")
print(eigval6dof)
print("\n Autovalores da matriz de dinâmica látero direcional")
print(eigvallatdir)
print('\n  Autovalor de rolamento puro determinado a partir do modelo reduzido de rolamento puro');
print(lamb_rp)
print("\n  Autovalores de dutch roll determinados a partir do modelo reduzido de duth roll")
print(lamb_dr)
print("\n  Autovalor de espiral determinado a partir do modelo reduzido de espiral")
print(lamb_esp)
#
# MODELOS DE ESPAÇO DE ESTADOS
#
# Modelos de espaço de estados relacionados à dinâmica látero direcional completa
# Entrada de aileron e leme - saída vetor de estado no SRA
C=np.identity(4);D=np.zeros([4,2])
ss_ld_4_4=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 4ª ordem onde a saída é o vetor de estado")
print(ss_ld_4_4)
# A saída é a variável de rolamento puro
C=np.array([[0,1,0,0]]);D=np.zeros([1,2])
ss_ld_4_rp=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 4ª ordem onde a saída é a variável de rolamento puro")
print(ss_ld_4_rp)
# A saída são as variáveis de dutch roll
C=np.array([[1,0,0,0],[0,0,1,0]]);D=np.zeros([2,2])
ss_ld_4_dr=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 4ª ordem onde a saída são as variáveis de dutch roll")
print(ss_ld_4_dr)
# A saída é a variável de espiral
C=np.array([[0,0,0,1]]);D=np.zeros([1,2])
ss_ld_4_esp=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 4ª ordem onde a saída é a variável de espiral")
print(ss_ld_4_esp)
# Modelo de espaço de estados da dinâmica reduzida de rolamento puro
C=np.identity(1);D=np.zeros([1,1])
ss_rp=ss(Arp,Brp,C,D)
print("Modelo de espaço de estados da dinâmica reduzida de rolamento puro")
print(ss_rp)
# Modelo de espaço de estados da dinâmica reduzida dutch roll
C=np.identity(2);D=np.zeros([2,1])
ss_dr=ss(Adr,Bdr,C,D)
print("Modelo de espaço de estados da dinâmica reduzida de dutch roll")
print(ss_dr)
# Modelo de espaço de estados da dinâmica reduzida espiral
C=np.identity(1);D=np.zeros([1,1])
ss_esp=ss(Aphi,Bphi,C,D)
print("Modelo de espaço de estados da dinâmica reduzida espiral")
print(ss_esp)
#
# Modelo de espaço de estados para a entrada de vento
# Entrada velocidade lateral do vento - saída vetor de estado no SRA
C=np.array([[1/Ve,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
D=np.array([[-1/Ve],[0],[0],[0]])
ss_ld_w=ss(Ald,Bwld,C,D) # A e Bw no SRC
# MODELOS DE FUNÇÃO DE TRANSFERÊNCIA
#
# Dinâmica látero direcional completa (4ª ordem)
ft_ld_4_4=tf(ss_ld_4_4)
print("Matriz de funções de transferência de 4ª ordem onde a saída é o vetor de estado")
print_zpk(ft_ld_4_4)
ft_ld_4_rp=tf(ss_ld_4_rp)
print("Matriz de funções de transferência de 4ª ordem onde a saída é a variável de rolamento puro")
print_zpk(ft_ld_4_rp)
ft_ld_4_dr=tf(ss_ld_4_dr)
print("Matriz de funções de transferência de 4ª ordem onde a saída são as variáveis de dutch roll")
print_zpk(ft_ld_4_dr)
ft_ld_4_esp=tf(ss_ld_4_esp)
print("Matriz de funções de transferência de 4ª ordem onde a saída é a variável de espiral")
print_zpk(ft_ld_4_esp)
# Funções de transferência dos modelos látero direcionais de ordem reduzida
ft_rp=tf(ss_rp)
print("Função de transferência da dinâmica reduzida de rolamento puro")
print_zpk(ft_rp)
ft_dr=tf(ss_dr)
print("Matriz de funções de transferência da dinâmica reduzida de dutch roll")
print_zpk(ft_dr)
ft_esp=tf(ss_esp)
print("Função de transferência da dinâmica reduzida espiral")
print_zpk(ft_esp)
# Funções de transferência para a resposta ao vento
ft_ld_w=tf(ss_ld_w)
print("Matriz de funções de transferência da dinâmica látero direcional para a entrada de vento lateral")
print_zpk(ft_ld_w)
#
# RESPOSTA EM FREQUÊNCIA COM RESPEITO AOS CONTROLES
#
plt.close('all')
fig=plt.figure(1);
bode(ss_ld_4_rp[0,0]) 
bode(ss_rp)
plt.suptitle(r'$Entrada\ \delta_a\, [rad]\ -\ saída\ p\, [rad/s]$')
plt.legend();plt.show()
#
fig=plt.figure(2);
bode(ss_ld_4_rp[0,1])
plt.suptitle(r'$Entrada\ \delta_r\, [rad]\ -\ saída\ p\,[rad/s]$')
plt.legend();plt.show()
#
fig=plt.figure(3);
bode(ss_ld_4_dr[0,1]) 
bode(ss_dr[0,0])
plt.suptitle(r'$Entrada\ \delta_r\, [rad]\ -\ saída\ \beta\,[rad]$')
plt.legend();plt.show()
#
fig=plt.figure(4);
bode(ss_ld_4_dr[1,1]) 
bode(ss_dr[1,0])
plt.suptitle(r'$Entrada\ \delta_r\, [rad]\ -\ saída\ r\,[rad/s]$')
plt.legend();plt.show()
#
fig=plt.figure(5);
bode(ss_ld_4_dr[0,0])
plt.suptitle(r'$Entrada\ \delta_a\, [rad]\ -\ saída\ \beta\,[rad]$')
plt.show()
#
fig=plt.figure(6);
bode(ss_ld_4_dr[1,0])
plt.suptitle(r'$Entrada\ \delta_a\, [rad]\ -\ saída\ r\,[rad/s]$')
plt.show()
#
fig=plt.figure(7);
bode(ss_ld_4_esp[0,1]) 
bode(ss_esp)
plt.suptitle(r'$Entrada\ \delta_r\, [rad]\ -\ saída\ \phi\,[rad]$')
plt.legend();plt.show()
#
fig=plt.figure(8);
bode(ss_ld_4_esp[0,0])
plt.suptitle(r'$Entrada\ \delta_a\, [rad]\ -\ saída\ \phi\,[rad]$')
plt.show()
#
# RESPOSTA EM FREQUÊNCIA COM RESPEITO AO VENTO
#
fig=plt.figure(9);
bode((np.pi/180)*ss_ld_4_4[0,1])
bode(ss_ld_w[0,0])
plt.suptitle(r'$Entradas\ \delta_r\,[°]\ e\ v_w\,[m/s]\ -\ saída\ \beta\,[rad]$');
plt.legend();plt.show()
#
fig=plt.figure(10);
bode((np.pi/180)*ss_ld_4_4[1,1])
bode(ss_ld_w[1,0])
plt.suptitle(r'$Entradas\  \delta_r\,[°]\  e\  v_w\,[m/s]\ -\ saída\ p\,[rad/s]$')
plt.legend();plt.show()
#
fig=plt.figure(11);
bode((np.pi/180)*ss_ld_4_4[2,1])
bode(ss_ld_w[2,0])
plt.suptitle(r'$Entradas\  \delta_r\,[°]\  e\  v_w\,[m/s]\ -\ saída\ r\,[rad/s]$')
plt.legend();plt.show()
#
fig=plt.figure(12);
bode((np.pi/180)*ss_ld_4_4[3,1]) 
bode(ss_ld_w[3,0])
plt.suptitle(r'$Entradas\  \delta_r\,[°]\  e\  v_w\,[m/s]\ -\ saída\ \phi\,[rad]$')
plt.legend();plt.show()