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
# Exercicio de calculo de equilibrio, linearizacao e simulacao. 
# Sao calculadas as respostas nao linear e linear a partir do equilibrio.
# Os casos simulacao sao aqueles vistos na aula anterior: resposta dos 4 casos de equilibrio
# (reto e nivelado permanente, voo permanente no plano vertical, manobra permanente no plano
# vertical, curva permanente nivelada). Outras respostas sao: aplicar uma condicao inicial 
# como uma perturbacao do equili­brio; aplicar um controle igual ao do equili­brio mais uma constante,
# aplicar vento em algum dos eixos do sistema de referencia do corpo (SRC).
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
eigvallong,_=np.linalg.eig(Al)
eigvallong=np.array(eigvallong)
#
# MODELOS REDUZIDOS DE PERÍODO CURTO E PERÍODO LONGO
#
# Converter do SRC para o SRA
# Converte de xc=[Du Dw Dq Dth DH] para xa=[DV Da Dq Dth DH]
# Matriz de Conversao xa = M.xc
ue=Xe[0];we=Xe[2]
M=np.array([[ue/Ve, we/Ve,0,0,0],[0,1/ue,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]])
# Matrizes convertidas - Vetor de estado no SRA
Aa=M@Al@np.linalg.inv(M)
Ba=M@Bl
Bwa=M@Bwl
#
# Matrizes A e B de periodo curto
Apc=np.array([[Aa[1,1]+Aa[1,3], Aa[1,2]],[Aa[2,1]+Aa[2,3], Aa[2,2]]])
Bpc=np.array([[Ba[1,0], Ba[1,1]],[Ba[2,0], Ba[2,1]]])
Bwpc=np.array([[Bwa[1,0], Bwa[1,1]],[Bwa[2,0], Bwa[2,1]]])
#
# Matrizes A e B de periodo Longo
# Submatrizes
Aplpl=np.array([[Aa[0,0], Aa[0,3], Aa[0,4]],
                [Aa[3,0], Aa[3,3], Aa[3,4]],
                [Aa[4,0], Aa[4,3], Aa[4,4]]])
Aplpc=np.array([[Aa[0,1], Aa[0,2]],
                [Aa[3,1], Aa[3,2]],
                [Aa[4,1], Aa[4,2]]])        
Bplc=np.array([[Ba[0,0], Ba[0,1]],
               [Ba[3,0], Ba[3,1]],
               [Ba[4,0], Ba[4,1]]])
Bwplc=np.array([[Bwa[0,0], Bwa[0,1]],
               [Bwa[3,0], Bwa[3,1]],
               [Bwa[4,0], Bwa[4,1]]])
Apc2=np.array([[Aa[1,1], Aa[1,2]],
               [Aa[2,1], Aa[2,2]]])
Apcpl=np.array([[Aa[1,0], Aa[1,3], Aa[1,4]], 
                [Aa[2,0], Aa[2,3], Aa[2,4]]])
# Matrizes A e B da dinamica de periodo longo
Apl=Aplpl-Aplpc@np.linalg.inv(Apc2)@Apcpl
Bpl=Bplc-Aplpc@np.linalg.inv(Apc2)@Bpc   
Bwpl=Bwplc-Aplpc@np.linalg.inv(Apc2)@Bwpc 
lamb_pl,v=np.linalg.eig(Apl)
lamb_pl=np.array(lamb_pl)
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
print("\n Matrizes da dinamica longitudinal")
print("\n Al = \n",Al)
print("\n Bl = \n",Bl)
print("\n Bwl = \n",Bwl)
print("\n Matrizes da dinamica latero direcional")
print("\n Ald = \n",Ald)
print("\n Bld = \n",Bld)
print("\n Bwld = \n",Bwld)
print("Matrizes da dinâmica longitudinal no SRA")
print("\n A = \n",Aa)
print("\n B = \n",Ba)
print("\n Bw = \n",Bwa)
print("Matrizes do periodo curto")
print("\n Apc = \n",Apc)
print("\n Bpc = \n",Bpc)
print("\n Bwpc = \n",Bwpc)
print("Matrizes do periodo longo:")
print("\n Apl = \n",Apl)
print("\n Bpl = \n",Bpl)
print("\n Bwpl = \n",Bwpl)
# Imprime os autovalores
np.set_printoptions(formatter={'complex_kind': lambda x: f"{x.real:.4f}+{x.imag:.4f}j"})
print("\n Estudo da dinâmica da aeronave a partir dos autovalores")
print("\n Autovalores da matriz de dinâmica de 6 graus de liberdade")
print(eigval6dof)
print("\n Autovalores da matriz de dinâmica longitudinal")
print(eigvallong)
eigvallatdir,_=np.linalg.eig(Ald)
eigvallatdir=np.array(eigvallatdir)
print("\n Autovalores da matriz de dinâmica látero direcional")
print(eigvallatdir)
print('\n  Autovalores de periodo curto determinados a partir do modelo reduzido de periodo curto');
lamb_pc,v = np.linalg.eig(Apc)
lamb_pc=np.array(lamb_pc)
print(lamb_pc)
print("\n  Autovalores de periodo longo determinados a partir do modelo reduzido de periodo longo")
print(lamb_pl)
#
# MODELOS DE ESPAÇO DE ESTADOS
#
# Modelos de espaço de estados relacionados à dinâmica longitudinal completa
# A saída são todas as variáveis de estado
C=np.identity(5);D=np.zeros([5,2])
ss_long_5_5=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 5ª ordem onde a saída é o vetor de estado")
print(ss_long_5_5)
# A saída são as variáveis de período curto
C=np.array([[0,1,0,0,0],[0,0,1,0,0]]);D=np.zeros([2,2])
ss_long_5_pc=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 5ª ordem onde a saída são as variáveis de período curto")
print(ss_long_5_pc)
# A saída são as variáveis de período longo
C=np.array([[1,0,0,0,0],[0,0,0,1,0],[0,0,0,0,1]]);D=np.zeros([3,2])
ss_long_5_pl=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 5ª ordem onde a saída são as variáveis de período longo")
print(ss_long_5_pl)
# A saída é o ângulo de trajetória
C=np.array([[0,-1,0,1,0]]);D=np.zeros([1,2])
ss_long_5_lb=ss(Aa,Ba,C,D)
print("Modelo de espaço de estados de 5ª ordem onde a saída é o ângulo de trajetória")
print(ss_long_5_lb)
# Modelo de espaço de estados da dinâmica reduzida de período curto
C=np.identity(2);D=np.zeros([2,2])
ss_pc=ss(Apc,Bpc,C,D)
print("Modelo de espaço de estados da dinâmica reduzida de período curto")
print(ss_pc)
# Modelo de espaço de estados da dinâmica reduzida de período longo
C=np.identity(3);D=np.zeros([3,2])
ss_pl=ss(Apl,Bpl,C,D)
print("Modelo de espaço de estados da dinâmica reduzida de período longo")
print(ss_pl)
#
# MODELOS DE FUNÇÃO DE TRANSFERÊNCIA
#
# Dinâmica longitudinal completa (5ª ordem)
ft_long_5_5=tf(ss_long_5_5)
print("Matriz de funções de transferência de 5ª ordem onde a saída é o vetor de estado")
print(ft_long_5_5)
ft_long_5_pc=tf(ss_long_5_pc)
print("Matriz de funções de transferência de 5ª ordem onde a saída são as variáveis de período curto")
print(ft_long_5_pc)
ft_long_5_pl=tf(ss_long_5_pl)
print("Matriz de funções de transferência de 5ª ordem onde a saída são as variáveis de período longo")
print(ft_long_5_pl)
ft_long_5_lb=tf(ss_long_5_lb)
print("Matriz de funções de transferência de 5ª ordem onde a saída é o ângulo de trajetória")
print(ft_long_5_lb)
# Funções de transferência da dinâmica reduzida de período curto
ft_pc=tf(ss_pc)
print("Matriz de funções de transferência da dinâmica reduzida de período curto")
print(ft_pc)
ft_pl=tf(ss_pl)
print("Matriz de funções de transferência da dinâmica reduzida de período longo")
print(ft_pl)
# 
# IMPRESSÃO DAS FUNÇÕES DE TRANSFERÊNCIA NO FORMATO FATORADO (zeros, pólos e ganho)
print("Funções de transferência do modelo longitudinal completo")
print_zpk(ft_long_5_5)
print("Funções de transferência do modelo reduzido de período curto")
print_zpk(ft_pc)
print("Funções de transferência do modelo reduzido de período longo")
print_zpk(ft_pl)