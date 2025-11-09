# Script para testar os calculos
# Escolhe o avião
from Modelos_Avioes import parametros_aviao_conceitual
# Módulo de variáveis globais
import parametros
# Importação de sub rotinas
from equilibrio import eqRetNiv,eqPlaVert,eqPullUp,eqCurvNiv
# Cria um objeto com os parâmetros do avião
param=parametros_aviao_conceitual()
# Passa os parâmetros para o módulo de variáveis globais
parametros.paraviao=param
# Importações genéricas
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from modelos_simulacao import simula_resposta_nao_linear
#
# Script para realizar simulações. É possível:
    # Calcular resposta ao equilíbrio - 4 casos
    # Aplicar uma condição inicial como uma perturbação do equilíbrio
    # Aplicar um controle igual ao do equilíbrio mais uma constante
    # Aplicar vento em algum dos eixos do sistema de referência do corpo (SRC)
#    
print("Opções do cálculo de equilíbrio:\n 1: voo reto e nivelado\n 2: voo permanente no plano vertical\n"+
      " 3: pull up/push-over\n 4: curva nivelada permanente")
optEq=int(input("Digite o número referente a sua escolha: "))
Ve = float(input("Digite a velocidade no equilíbrio (m/s): "))
He = float(input("Digite a altitude no equilíbrio (m): "))
if optEq==1:
    print("Equilibrio com voo reto e nivelado")
    Xe,Ue=eqRetNiv(Ve,He)
    np.set_printoptions(precision=3)
    print("Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue)
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f °" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
elif optEq==2:
    print("Equilibrio com voo permanente no plano vertical")
    Hp = float(input("Digite a razão de subida desejada (m/s): "))
    Xe,Ue,Hpe,gamae=eqPlaVert(Ve,He,Hp)
    np.set_printoptions(precision=3)
    print("Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue);
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
    print("Razao de subida no equilibrio: %f m/s" % (Hpe))
    print("Angulo de trajetoria no equilibrio: %f°" % (gamae*180/np.pi))
elif optEq==3:
    print("Equilibrio com manobra permanente no plano vertical")
    gama0 = float(input("Digite o ângulo de trajetória no equilíbrio (graus): "))
    gama0=gama0*np.pi/180
    nz = float(input("Digite o fator de carga normal desejado (adm): "))
    Xe,Ue,gamap=eqPullUp(Ve,He,gama0,nz)
    np.set_printoptions(precision=3)
    print("Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue);
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
    print("Taxa de variação do angulo de trajetoria no equilibrio: %f°/s" % (gamap*180/np.pi))
else:
    print("Equilibrio em curva permanente")
    betae = float(input("Digite o ângulo de derrapagem (graus): "))
    betae=betae*np.pi/180
    ny=float(input("Digite o fator de carga lateral desejado (adm): "))
    Xe,Ue,psip=eqCurvNiv(Ve,He,betae,ny)
    np.set_printoptions(precision=3)
    print("Vetor de estado no equilibrio");print("Xe = ",Xe);
    print("Vetor de controle no equilibrio");print("Ue = ",Ue);
    alphae=np.arctan2(Xe[2],Xe[0])
    print("Angulo de ataque no equilibrio: %f°" % (alphae*180/np.pi))
    print("Angulo de deflexao do profundor no equilibrio: %f°" % (Ue[1]*180/np.pi))
    print("Angulo de deflexao dos ailerons no equilibrio: %f°" % (Ue[2]*180/np.pi))
    print("Angulo de deflexao do leme no equilibrio: %f°" % (Ue[3]*180/np.pi))
    print("Taxa de variação do angulo de guinada no equilibrio: %f°/s" % (psip*180/np.pi))
# Parametros da simulacao
# Condicao inicial
X0=np.array(Xe)
# Perturbacao
pert=int(input("Aplicar perturbação no estado de equilíbrio (1 - sim), (0 - não): "))
if pert==1:
    var=int(input("Digite o número da variável de estado para a qual aplicar a perturbação (1 a 12): "))
    valor=float(input("Digite o valor da perturbação na unidade da variável de estado " 
                      +"(padrão do vetor de estado, mas ângulos em graus): "))
    if var==7 or var==8 or var==9:
        valor=valor*np.pi/180
    X0[var-1]=X0[var-1]+valor
# Controles de equilibrio
dpe=Ue[0];dee=Ue[1];dae=Ue[2];dre=Ue[3];
du=np.zeros(4);dtu=np.zeros(4);
pert=int(input("Aplicar perturbação no controle de equilíbrio (1 - sim), (0 - não): "))
if pert==1:
    var=int(input("Digite o número da variável de controle para a qual aplicar a perturbação (1 a 4): "))
    valor=float(input("Digite o valor da perturbação na unidade da variável de controle " 
                      +"(manete adimensional, deflexões em graus): "))
    if var==2 or var==3 or var==4:
        valor=valor*np.pi/180
    du[var-1]=valor
    valor=float(input("Digite o tempo em que a perturbação é aplicada (s): "))
    dtu[var-1]=valor
# Perturbacao do controle         
ddp=du[0];dde=du[1];dda=du[2];ddr=du[3];
# Tempos de perturbacao
tcp=dtu[0];tce=dtu[1];tca=dtu[2];tcr=dtu[3]
# Parametros do vento
duw=np.zeros(3);dtuw=np.zeros(3);
pert=int(input("Aplicar vento constante no SRC? (1 - sim), (0 - não): "))
if pert==1:
    var=int(input("Digite o número da velocidade do vento no SRC (1 a 3): "))
    valor=float(input("Digite o valor da perturbação da velocidade do vento (m/s): "))
    duw[var-1]=valor
    valor=float(input("Digite o tempo em que a perturbação é aplicada (s): "))
    dtuw[var-1]=valor
uw=duw[0];vw=duw[1];ww=duw[2];
tu=dtuw[0];tv=dtuw[1];tw=dtuw[2];
# Tempo da simulacao
T=float(input("Digite a duração da simulação (s): "))
# Parametros da simulacao
p=[dpe,dee,dae,dre,ddp,dde,dda,ddr,tcp,tce,tca,tcr,uw,vw,ww,tu,tv,tw]
# Chama a simulacao
sol = solve_ivp(simula_resposta_nao_linear,[0,T],X0,args = p,rtol=1e-4,atol=1e-8,max_step=T/500)
# Graficos
plt.close('all')
plt.figure(1)
plt.subplot(2,3,1);plt.plot(sol.t,sol.y[0])
plt.xlabel('t(s)');plt.ylabel('u (m/s)')
plt.subplot(2,3,2);plt.plot(sol.t,sol.y[1])
plt.xlabel('t(s)');plt.ylabel('v (m/s)')
plt.subplot(2,3,3);plt.plot(sol.t,sol.y[2])
plt.xlabel('t(s)');plt.ylabel('w (m/s)')
plt.subplot(2,3,4);plt.plot(sol.t,sol.y[3])
plt.xlabel('t(s)');plt.ylabel('p (rad/s)')
plt.subplot(2,3,5);plt.plot(sol.t,sol.y[4])
plt.xlabel('t(s)');plt.ylabel('q (rad/s)')
plt.subplot(2,3,6);plt.plot(sol.t,sol.y[5])
plt.xlabel('t(s)');plt.ylabel('r (rad/s)')
plt.figure(2)
plt.subplot(2,3,1);plt.plot(sol.t,sol.y[6]*180/np.pi)
plt.xlabel('t(s)');plt.ylabel('phi (°)')
plt.subplot(2,3,2);plt.plot(sol.t,sol.y[7]*180/np.pi)
plt.xlabel('t(s)');plt.ylabel('theta (°)')
plt.subplot(2,3,3);plt.plot(sol.t,sol.y[8]*180/np.pi)
plt.xlabel('t(s)');plt.ylabel('psi (°)')
plt.subplot(2,3,4);plt.plot(sol.t,sol.y[9])
plt.xlabel('t(s)');plt.ylabel('x0 (m)')
plt.subplot(2,3,5);plt.plot(sol.t,sol.y[10])
plt.xlabel('t(s)');plt.ylabel('y0 (m)')
plt.subplot(2,3,6);plt.plot(sol.t,sol.y[11])
plt.xlabel('t(s)');plt.ylabel('h (m)')
#
fig3=plt.figure(3)
ax = fig3.add_subplot(111, projection='3d')
ax.plot(sol.y[9]/1E3,sol.y[10]/1E3,sol.y[11]/1E3)
ax.set_xlim(min(sol.y[9])/1E3, max(sol.y[9])/1E3)
ax.set_ylim(min(sol.y[9])/1E3, max(sol.y[9])/1E3)
ax.set_xlabel('x (km)');ax.set_ylabel('y (km)');ax.set_zlabel('H (km)')