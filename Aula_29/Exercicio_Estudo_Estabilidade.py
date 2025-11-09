# Script para testar os calculos
# Escolhe o avião
from Modelos_Avioes import parametros_aviao_conceitual
# Módulo de variáveis globais
import parametros
import varredura
# Rotinas de mecanica de voo
from equilibrio import eqRetNiv,eqPlaVert,eqPullUp,eqCurvNiv
from linearizar import linearizar
# Importações genéricas
import numpy as np
import matplotlib.pyplot as plt
# Toolbox de controle
from control.matlab import *
#
# DECLARAÇÃO DE CONSTANTES
#
# Matriz de transformacao de estado
# X = [u v w p q r phi theta psi x0 y0 H]'
# X2 = [u w q theta H beta p r phi psi x0 y0]'
# X2=T.X
T=np.zeros((12,12))
T[0,0]=1;T[1,2]=1;T[2,4]=1;T[3,7]=1;T[4,11]=1;
T[5,1]=1;T[6,3]=1;T[7,5]=1;T[8,6]=1;
T[9,8]=1;T[10,9]=1;T[11,10]=1;
#
# DECLARAÇÃO DE FUNÇÕES
#
# Função que agrupa os passos de: cálculo do equilíbrio, linearização, separação das dinâmicas
# longitudinal e látero direcional. Os cálculos são feitos para modelo de avião alterado de acordo
# com uma entrada especificada.
def equ_lin_sep(Ve,He):
    # Cálculo de equilíbrio com voo reto e nivelado
    # Equilíbrio
    Xe,Ue=eqRetNiv(Ve,He)
    # Linearização
    A,B,Bw,fe = linearizar(Xe,Ue)
    # Matrizes com as variáveis de estado e entradas agrupadas em longitudinal e látero direcional
    A2=T@A@np.linalg.inv(T);B2=T@B
    # Separacao das dinamicas longitudinal e latero direcional
    Al=A2[0:5,0:5];Bl=B2[0:5,0:2]
    Ald=A2[5:9,5:9];Bld=B2[5:9,2:4]
    return Al,Bl,Ald,Bld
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
print("Equilíbrio calculado para voo reto e nivelado")
Ve = float(input("Digite a velocidade no equilíbrio (m/s): "))
He = float(input("Digite a altitude no equilíbrio (m): "))
# Realiza o primeiro cálculo para os parametros nominais
varredura.VAR=0;varredura.VAL=1
# Calcula os modelos lineares longitudinal e látero direcional
Al,Bl,Ald,Bld=equ_lin_sep(Ve,He)
# Modelos de espaço de estados
Cl=np.identity(5);Dl=np.zeros([5,2])
ss_long_5_5=ss(Al,Bl,Cl,Dl)
Cld=np.identity(4);Dld=np.zeros([4,2])
ss_ld_4_4=ss(Ald,Bld,Cld,Dld)
# Mapa  de pólos no plano complexo 
ppln=poles(ss_long_5_5)
fig1=plt.figure(1);plt.title('Mapa de pólos - Dinâmica longitudinal')
plt.plot(np.real(ppln),np.imag(ppln),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
fig2=plt.figure(2);plt.title('Mapa de pólos - Dinâmica Látero-Direcional')
ppldn=poles(ss_ld_4_4)
plt.plot(np.real(ppldn),np.imag(ppldn),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
# Varredura do Cma
varredura.VAR=1 # Cma - variável global passada para a função de parâmetros pelo módulo varredura
legenda=['Nominal']
for i in range(21):
    varredura.VAL=(i-5)/10 # Vai de -0,5*Cma a 1,5*Cma
    legenda.append(str(varredura.VAL)+'.Cma')
    # Cria um objeto com os parâmetros do avião
    param=parametros_aviao_conceitual()
    # Passa os parâmetros para o módulo de variáveis globais
    parametros.paraviao=param
    # Calcula os modelos lineares longitudinal e látero direcional
    Al,Bl,Ald,Bld=equ_lin_sep(Ve,He)
    # Modelos de espaço de estados
    ss_long_5_5=ss(Al,Bl,Cl,Dl)
    ss_ld_4_4=ss(Ald,Bld,Cld,Dld)
    # Mapa  de pólos no plano complexo 
    pp=poles(ss_long_5_5)
    plt.figure(fig1)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    plt.figure(fig2)
    pp=poles(ss_ld_4_4)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    #  
plt.figure(fig1);plt.grid();plt.legend(legenda);plt.show()
plt.figure(fig2);plt.grid();plt.legend(legenda);plt.show()
# Cnb
# Mapa  de pólos no plano complexo 
fig3=plt.figure(3);plt.title('Mapa de pólos - Dinâmica longitudinal')
plt.plot(np.real(ppln),np.imag(ppln),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
fig4=plt.figure(4);plt.title('Mapa de pólos - Dinâmica Látero-Direcional')
plt.plot(np.real(ppldn),np.imag(ppldn),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
# Varredura do Cnb
varredura.VAR=2 # Cnb - variável global passada para a função de parâmetros pelo módulo varredura
legenda=['Nominal']
for i in range(21):
    varredura.VAL=(i-5)/10 # Vai de -0,5*Cnb a 1,5*Cnb
    legenda.append(str(varredura.VAL)+'.Cnb')
    # Cria um objeto com os parâmetros do avião
    param=parametros_aviao_conceitual()
    # Passa os parâmetros para o módulo de variáveis globais
    parametros.paraviao=param
    # Calcula os modelos lineares longitudinal e látero direcional
    Al,Bl,Ald,Bld=equ_lin_sep(Ve,He)
    # Modelos de espaço de estados
    ss_long_5_5=ss(Al,Bl,Cl,Dl)
    ss_ld_4_4=ss(Ald,Bld,Cld,Dld)
    # Mapa  de pólos no plano complexo 
    pp=poles(ss_long_5_5)
    plt.figure(fig3)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    plt.figure(fig4)
    pp=poles(ss_ld_4_4)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    #  
plt.figure(fig3);plt.grid();plt.legend(legenda);plt.show()
plt.figure(fig4);plt.grid();plt.legend(legenda);plt.show()
# Ixx
# Mapa  de pólos no plano complexo 
fig5=plt.figure(5);plt.title('Mapa de pólos - Dinâmica longitudinal')
plt.plot(np.real(ppln),np.imag(ppln),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
fig6=plt.figure(6);plt.title('Mapa de pólos - Dinâmica Látero-Direcional')
plt.plot(np.real(ppldn),np.imag(ppldn),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
# Varredura do Ixx
varredura.VAR=3 # Ixx - variável global passada para a função de parâmetros pelo módulo varredura
legenda=['Nominal']
for i in range(10):
    varredura.VAL=(2*i+2)/10 # Vai de 0.2*Ixx a 2*Ixx
    legenda.append(str(varredura.VAL)+'.Ixx')
    # Cria um objeto com os parâmetros do avião
    param=parametros_aviao_conceitual()
    # Passa os parâmetros para o módulo de variáveis globais
    parametros.paraviao=param
    # Calcula os modelos lineares longitudinal e látero direcional
    Al,Bl,Ald,Bld=equ_lin_sep(Ve,He)
    # Modelos de espaço de estados
    ss_long_5_5=ss(Al,Bl,Cl,Dl)
    ss_ld_4_4=ss(Ald,Bld,Cld,Dld)
    # Mapa  de pólos no plano complexo 
    pp=poles(ss_long_5_5)
    plt.figure(fig5)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    plt.figure(fig6)
    pp=poles(ss_ld_4_4)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    #  
plt.figure(fig5);plt.grid();plt.legend(legenda);plt.show()
plt.figure(fig6);plt.grid();plt.legend(legenda);plt.show()
# Iyy
# Mapa  de pólos no plano complexo 
fig7=plt.figure(7);plt.title('Mapa de pólos - Dinâmica longitudinal')
plt.plot(np.real(ppln),np.imag(ppln),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
fig8=plt.figure(8);plt.title('Mapa de pólos - Dinâmica Látero-Direcional')
plt.plot(np.real(ppldn),np.imag(ppldn),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
# Varredura do Iyy
varredura.VAR=4 # Iyy - variável global passada para a função de parâmetros pelo módulo varredura
legenda=['Nominal']
for i in range(10):
    varredura.VAL=(2*i+2)/10 # Vai de 0.2*Iyy a 2*Iyy
    legenda.append(str(varredura.VAL)+'.Iyy')
    # Cria um objeto com os parâmetros do avião
    param=parametros_aviao_conceitual()
    # Passa os parâmetros para o módulo de variáveis globais
    parametros.paraviao=param
    # Calcula os modelos lineares longitudinal e látero direcional
    Al,Bl,Ald,Bld=equ_lin_sep(Ve,He)
    # Modelos de espaço de estados
    ss_long_5_5=ss(Al,Bl,Cl,Dl)
    ss_ld_4_4=ss(Ald,Bld,Cld,Dld)
    # Mapa  de pólos no plano complexo 
    pp=poles(ss_long_5_5)
    plt.figure(fig7)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    plt.figure(fig8)
    pp=poles(ss_ld_4_4)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    #  
plt.figure(fig7);plt.grid();plt.legend(legenda);plt.show()
plt.figure(fig8);plt.grid();plt.legend(legenda);plt.show()
# Izz
# Mapa  de pólos no plano complexo 
fig9=plt.figure(9);plt.title('Mapa de pólos - Dinâmica longitudinal')
plt.plot(np.real(ppln),np.imag(ppln),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
fig10=plt.figure(10);plt.title('Mapa de pólos - Dinâmica Látero-Direcional')
plt.plot(np.real(ppldn),np.imag(ppldn),linestyle='none',marker='*',markersize=12)
plt.xlabel('Real');plt.ylabel('Imag')
# Varredura do Izz
varredura.VAR=5 # Izz - variável global passada para a função de parâmetros pelo módulo varredura
legenda=['Nominal']
for i in range(10):
    varredura.VAL=(2*i+2)/10 # Vai de 0.2*Izz a 2*Izz
    legenda.append(str(varredura.VAL)+'.Izz')
    # Cria um objeto com os parâmetros do avião
    param=parametros_aviao_conceitual()
    # Passa os parâmetros para o módulo de variáveis globais
    parametros.paraviao=param
    # Calcula os modelos lineares longitudinal e látero direcional
    Al,Bl,Ald,Bld=equ_lin_sep(Ve,He)
    # Modelos de espaço de estados
    ss_long_5_5=ss(Al,Bl,Cl,Dl)
    ss_ld_4_4=ss(Ald,Bld,Cld,Dld)
    # Mapa  de pólos no plano complexo 
    pp=poles(ss_long_5_5)
    plt.figure(fig9)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    plt.figure(fig10)
    pp=poles(ss_ld_4_4)
    plt.plot(np.real(pp),np.imag(pp),linestyle='none',marker='x')
    plt.xlabel('Real');plt.ylabel('Imag')
    #  
plt.figure(fig9);plt.grid();plt.legend(legenda);plt.show()
plt.figure(fig10);plt.grid();plt.legend(legenda);plt.show()