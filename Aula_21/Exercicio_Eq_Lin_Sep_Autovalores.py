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
np.set_printoptions(formatter={'float': '{: 0.4f}'.format})
np.set_printoptions(linewidth=np.inf)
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
# Mostra as matrizes na tela
print("\n Matrizes da dinamica linearizada: ")
print("\n A =\n ",A)
print("\n B = \n",B)
print("\n Bw = \n",Bw)
print("\n fe = \n",fe)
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
print("\n Modelo com as variáveis de estado reordenadas")
print("\n Matrizes para o novo vetor de estado e de vento")
print("\n A = \n",A2)
print("\n B = \n",B2)
print("\n Bw = \n",Bw2)
# Separacao das dinamicas longitudinal e latero direcional
Al=A2[0:5,0:5];Bl=B2[0:5,0:2];Bwl=Bw2[0:5,0:2]
Ald=A2[5:9,5:9];Bld=B2[5:9,2:4];Bwld=Bw2[5:9,2:3]
print("\n Desacoplamento das dinâmicas longitudinal e látero direcional")
print("\n Matrizes da dinamica longitudinal")
print("\n Al = \n",Al)
print("\n Bl = \n",Bl)
print("\n Bwl = \n",Bwl)
print("\n Matrizes da dinamica latero direcional")
print("\n Ald = \n",Ald)
print("\n Bld = \n",Bld)
print("\n Bwld = \n",Bwld)
# Autovalores
eigval6dof,_=np.linalg.eig(A) # Dinâmica completa
eigval6dof=np.array(eigval6dof)
print("\n Estudo da dinâmica da aeronave a partir dos autovalores")
print("\n Autovalores da matriz de dinâmica de 6 graus de liberdade")
print(eigval6dof)
#
eigval6dof2,_=np.linalg.eig(A2) # Dinâmica completa
eigval6dof2=np.array(eigval6dof2)
print("\n Estudo da dinâmica da aeronave a partir dos autovalores")
print("\n Autovalores da matriz de dinâmica A2 de 6 graus de liberdade")
print(eigval6dof2)
#
eigvallong,_=np.linalg.eig(Al)
eigvallong=np.array(eigvallong)
print("\n Autovalores da matriz de dinâmica longitudinal")
print(eigvallong)
eigvallatdir,_=np.linalg.eig(Ald)
eigvallatdir=np.array(eigvallatdir)
print("\n Autovalores da matriz de dinâmica látero direcional")
print(eigvallatdir)
#