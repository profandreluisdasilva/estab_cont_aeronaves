# Script para testar os calculos
# Escolhe o avião
from Modelos_Avioes import parametros_aviao_conceitual
# Módulo de variáveis globais
import parametros
# Rotinas de mecanica de voo
from equilibrio import eqRetNiv,eqPlaVert,eqPullUp,eqCurvNiv
from modelos_simulacao import simula_resposta_nao_linear,simula_resposta_linear
from linearizar import linearizar
from entradas import vento_SRC
# Importações genéricas
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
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
#
# Linearizacao
A,B,Bw,fe = linearizar(Xe,Ue)
# Salva as variaveis globais
parametros.XE=Xe;parametros.UE=Ue
parametros.A=A;parametros.B=B;parametros.BW=Bw;parametros.FE=fe
# Mostra as matrizes na tela
print("Matrizes da dinamica linearizada: ")
print("A = ",A)
print("B = ",B)
print("Bw = ",Bw)
print("fe = ",fe)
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
p=[ddp,dde,dda,ddr,tcp,tce,tca,tcr,uw,vw,ww,tu,tv,tw]
# Chama a simulacao
sol = solve_ivp(simula_resposta_nao_linear,[0,T],X0,args = p,rtol=1e-4,atol=1e-8)
### Simulacao linear ###
# Condicao inicial do estado incremental
x0=X0-Xe
print("x0 = ",x0)

# Chama a simulacao
sol_l = solve_ivp(simula_resposta_linear,[0,T],x0,args = p,rtol=1e-4,atol=1e-8,max_step=T/500)
# Soma o estado de equilibrio
Nl=sol_l.t.size
Xl=np.zeros((12,Nl))
for j in range(Nl):
    Xl[:,j] = sol_l.y[:,j]+Xe
# Calcula a resposta da velocidade no SRA
# Não linear
Nnl=sol.t.size
Va=np.empty(Nnl);alpha=np.empty(Nnl);beta=np.empty(Nnl) # Inicialização dos variáveis aerodinâmicas
UW=np.array([uw,vw,ww]);TW=np.array([tu,tv,tw]) # Parâmetros da função de vento
u=sol.y[0];v=sol.y[1];w=sol.y[2] # Velocidades inerciais
for i in range(Nnl):
    vento=vento_SRC(sol.t[i],UW,TW)
    # Velocidades u, v e w aerodinâmicas (inercial menos vento)
    ua=u[i]-vento[0] 
    va=v[i]-vento[1]
    wa=w[i]-vento[2]
    # Velocidade no SRA
    Va[i]=np.sqrt(ua**2+va**2+wa**2)
    alpha[i]=np.arctan2(wa,ua)
    beta[i]=np.arcsin(va/Va[i])
# Linear
betae=np.sin(Xe[1]/Ve) # beta no equilíbrio
ue=Xe[0];ve=Xe[1];we=Xe[2];
Val=np.empty(Nl);alphal=np.empty(Nl);betal=np.empty(Nl) # Inicialização dos variáveis aerodinâmicas
Du=sol_l.y[0];Dv=sol_l.y[1];Dw=sol_l.y[2] # Velocidades inerciais
for i in range(Nl):
    vento=vento_SRC(sol_l.t[i],UW,TW)
    # Variações de velocidade Du, Dv e Dw aerodinâmicas (inercial menos vento)
    Dua=Du[i]-vento[0] 
    Dva=Dv[i]-vento[1]
    Dwa=Dw[i]-vento[2]
    # Velocidade no SRA
    DVa=(Dua*ue+Dva*ve+Dwa*we)/Ve
    Dalpha=Dwa/ue    
    Dbeta=Dva/Ve
    Val[i]=Ve+DVa
    alphal[i]=alphae+Dalpha
    betal[i]=betae+Dbeta
#    
# Graficos
plt.close('all')
plt.figure(1)
plt.subplot(2,3,1);plt.plot(sol.t,Va, label = "NL")
plt.plot(sol_l.t,Val, label = "lin")
plt.xlabel('t(s)');plt.ylabel('Va (m/s)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,2);plt.plot(sol.t,alpha*180/np.pi, label = "NL")
plt.plot(sol_l.t,alphal*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('alpha (graus)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,3);plt.plot(sol.t,sol.y[4]*180/np.pi, label = "NL")
plt.plot(sol_l.t,Xl[4]*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('q (graus/s)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,4);plt.plot(sol.t,sol.y[7]*180/np.pi, label = "NL")
plt.plot(sol_l.t,Xl[7]*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('theta (graus)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,5);plt.plot(sol.t,sol.y[9], label = "NL")
plt.plot(sol_l.t,Xl[9], label = "lin")
plt.xlabel('t(s)');plt.ylabel('x0 (m)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,6);plt.plot(sol.t,sol.y[11], label = "NL")
plt.plot(sol_l.t,Xl[11], label = "lin")
plt.xlabel('t(s)');plt.ylabel('H (m)')
plt.legend();plt.grid();plt.show()
#
plt.figure(2)
plt.subplot(2,3,1);plt.plot(sol.t,beta*180/np.pi, label = "NL")
plt.plot(sol_l.t,betal*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('beta (graus)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,2);plt.plot(sol.t,sol.y[3]*180/np.pi, label = "NL")
plt.plot(sol_l.t,Xl[3]*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('p (graus/s)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,3);plt.plot(sol.t,sol.y[5]*180/np.pi, label = "NL")
plt.plot(sol_l.t,Xl[5]*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('r (graus/s)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,4);plt.plot(sol.t,sol.y[6]*180/np.pi, label = "NL")
plt.plot(sol_l.t,Xl[6]*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('phi (graus)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,5);plt.plot(sol.t,sol.y[8]*180/np.pi, label = "NL")
plt.plot(sol_l.t,Xl[8]*180/np.pi, label = "lin")
plt.xlabel('t(s)');plt.ylabel('psi (graus)')
plt.legend();plt.grid();plt.show()
#
plt.subplot(2,3,6);plt.plot(sol.t,sol.y[10], label = "NL")
plt.plot(sol_l.t,Xl[10], label = "lin")
plt.xlabel('t(s)');plt.ylabel('y0 (m)')
plt.legend();plt.grid();plt.show()
#
fig3=plt.figure(3)
ax = fig3.add_subplot(111, projection='3d')
ax.plot(sol.y[9]/1E3,sol.y[10]/1E3,sol.y[11]/1E3)
ax.plot(Xl[9]/1E3,Xl[10]/1E3,Xl[11]/1E3);
ax.set_xlim(min(sol.y[9])/1E3, max(sol.y[9])/1E3)
ax.set_ylim(min(sol.y[9])/1E3, max(sol.y[9])/1E3)
ax.set_xlabel('x (km)');ax.set_ylabel('y (km)');ax.set_zlabel('H (km)')
#
# Energia mecânica
Ep=np.empty(Nnl);Ec=np.empty(Nnl);Em=np.empty(Nnl)
h=sol.y[11]
m=parametros.paraviao.m;g=parametros.paraviao.g
for i in range(Nnl):
    Ep[i]=m*g*h[i]
    V=np.sqrt(u[i]**2+v[i]**2+w[i]**2)
    Ec[i]=0.5*m*V**2
    Em[i]=Ec[i]+Ep[i]
#
plt.figure(4)
plt.subplot(3,1,1);plt.plot(sol.t,Ec/1E6)
plt.xlabel('t(s)');plt.ylabel('E_C (MJ)')
plt.grid();plt.show()
#
plt.subplot(3,1,2);plt.plot(sol.t,Ep/1E6)
plt.xlabel('t(s)');plt.ylabel('E_P (MJ)')
plt.grid();plt.show()
#
plt.subplot(3,1,3);plt.plot(sol.t,Em/1E6)
plt.xlabel('t(s)');plt.ylabel('E_M (MJ)')
plt.grid();plt.show()
#