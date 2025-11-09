# -*- coding: utf-8 -*-
"""
Created on Mon Oct  3 09:30:41 2022

@author: ANDRÉ LUIS DA SILVA
"""
from modelo_ambiental import ISA
from scipy.optimize import fsolve
import numpy as np
#
# Programa para calcular equilibrio em voo simétrico (longitudinal)
#
# FUNCOES AUXILIARES
#
# Funcao contendo as equacoes que devem ser resolvidas no equilibrio
def equacoes_equilibrio(x,*dados):
    # Equações do equilíbrio longitudinal: 
    # Somatório de forças nas direções x e z do sistema de referência do corpo. 
    # Momento de arfagem resultante.
    # Para que a aeronave esteja em equilíbrio longitudinal, as duas forças e o
    # momento resultante devem ser nulos.
    # Entradas
    # alfa: ângulo de ataque [rad]
    # deltae: ângulo de deflexão do profundor [rad]
    # CT: coeficiente de tração [adm]
    # Saídas
    # Cx: Coeficiente da força resultante no eixo x do corpo 
    # Cz: Coeficiente da força resultante no eixo y do corpo
    # Cm: Coeficiente de momento de arfagem resultante
    #
    ## Passagem de parametros
    Ve,rhoe,gamae,alfaT,m,g,S,h,ztau,cw,b,lt,ST,zw,zT,Fd,Gama,alfawr,deltaT = dados
    #
    # Entradas
    alfa=x[0]
    deltae=x[1]
    CT=x[2]
    #
    # Cálculo do modelo aerodinâmico
    paraer=np.array([b, S, lt, cw, h, ST, zw, zT, Fd, Gama, alfawr, deltaT])
    CL,CLT,CD,CLw,__,__,h0,Cm0,VT=modelo_aerodinamico(alfa,deltae,paraer)
    # Pressão dinâmica
    qe=0.5*rhoe*Ve**2
    # Coeficiente de força resultante na direção x (eixo do corpo)
    Cx=CL*np.sin(alfa)+CT*np.cos(alfaT)-m*g*np.sin(alfa+gamae)/(qe*S)-CD*np.cos(alfa)
    # Coeficiente de força resultante na direção z (eixo do corpo)
    Cz=-CL*np.cos(alfa)-CT*np.sin(alfaT)+m*g*np.cos(gamae+alfa)/(qe*S)-CD*np.sin(alfa)
    # Coeficiente de momento de arfagem
    Cm=Cm0+CLw*(h-h0)-VT*CLT+CT*(ztau/cw)*np.cos(alfaT)
    #
    # Saída
    coef = np.array([Cx,Cz,Cm])
    return coef
# FIM DA FUNCAO
#
# Funcao que define o modelo aerodinamico
def modelo_aerodinamico(alfa,deltae,dados):
    # Função para calcular um modelo aerodinâmico do "Cranfield Jetstream laboratory aircraft"
    # Retirado de: M.V. COOK. Flight Dynamics Principles: a linear systems approach to aircraft stability
    # and control. Butterworth-Heinemann, Oxford, 3a edition, 2012
    # Modelo útil para cálculo de um ponto de equilíbrio da dinâmica
    # longitudinal.
    # Entradas:
    # alfa [rad]: Ângulo de ataque da aeronave
    # deltae [rad]: Ângulo de deflexão do profundor
    # Saidas:
    # CL: coeficiente de sustentação da aeronave completa
    # CD: coeficiente de arrasto da aeronave completa
    # CLw: coeficiente de sustentação do conjunto asa-fuselagem
    # depsilona: derivada do ângulo de downwash na empenagem horizontal com
    # respeito ao ângulo de ataque da asa [adm]
    # K: Coeficiente de arrasto induzido [adm]
    # CLT: coeficiente de sustentação da empenagem horizontal
    # h0: posição do centro aerodinâmico do conjunto asa-fuselagem como fração
    # da corda média aerodinâmica
    # Cm0: coeficiente de momento rezidual do conjunto asa fuselagem
    # (sustentação nula)
    # VT: coeficiente de volume de cauda do conjunto asa-fuselagem
    #
    b=dados[0];S=dados[1];lt=dados[2];cw=dados[3];h=dados[4];ST=dados[5];zw=dados[6];
    zT=dados[7];Fd=dados[8];Gama=dados[9];alfawr=dados[10];deltaT=dados[11];
    # Aerodinâmica da asa-fuselagem
    CLwa=5.19 # Inclinação da curva CL-alfa do conjunto asa-fuselagem [1/rad]
    Cm0=-0.0711   # Coeficiente de momento rezidual do conjunto asa-fuselagem
    CD0=0.03  # Coeficiente de arrasto da aeronave completa para sustentação nula
    alfaw0=-2 # Ângulo de ataque de sustentação nula do conjunto asa-fuselagem [graus]
    alfaw0=alfaw0*np.pi/180
    h0=-0.08  # Centro aerodinâmico do conjunto asa-fuselagem. Medido como fração da corda média aerodinâmica da asa.
    #
    # Aerodinâmica da cauda
    CLTa=3.2  # Inclinação da curva CL-alfa da empenagem horizontal [1/rad]
    CLTd=2.414    # Derivada do coeficiente de sustentação da EH em função do ângulo de deflexão do profundor [1/rad]
    epsilon0=2    # Ângulo de downwash para sustentação nula [graus]
    epsilon0=epsilon0*np.pi/180
    # Cálculo de parâmetros da asa e da cauda
    Ar=b**2/S   # Alongamento da asa
    lT=lt-cw*(h-h0) # Braço de alavanca da EH [m]. Distância entre o ponto de 1/4 da EH e o CG medida no eixo x.
    VT=ST*lT/(S*cw)    # Coeficiente de volume de cauda da EH
    # Downwash na cauda (Stribling, C.B. 1984: “Basic Aerodynamics’’, Butterworth Ltd, 1984)
    x=lt/b # Posição da causa em relação à asa (fração da envergadura)
    z=(zw-zT)/b # Posição da causa em relação à asa (fração da envergadura)
    # Derivada do downwash com respeito ao ângulo de ataque da asa
    somatorio=0
    # Soma de 5 até 85
    gpr=np.pi/180
    for fi in range(5,85):
        np.cossenoquad=0.5*np.cos(fi*gpr)**2
        np.cosseno=0.5*np.cos(fi*gpr)
        raiz=np.sqrt(x**2+np.cosseno**2+z**2)
        argumento=(np.cossenoquad/raiz)*((x+raiz)/(np.cosseno**2+z**2)+x/(x**2+z**2))
        somatorio=somatorio+argumento 
    # FIM DO FOR   
    depsilona=(CLwa/(np.pi**2*Ar))*somatorio*gpr
    # Fator de arrasto induzido. Shevell, R.S. 1983: “Fundamentals of Flight’’, 2nd edition, Prentice Hall Inc., 1983.
    # A polar de arrasto é CD=CD0+K*CL^2, onde K é o fator de arrasto induzido
    sd=0.9998+0.0421*(Fd/b)-2.6286*(Fd/b)**2+2*(Fd/b)**3 # Fator de arrasto da fuselagem
    kD=-3.333e-4*Gama**2+6.667e-5*Gama+0.38 # Constante empírica
    e=1/(np.pi*Ar*kD*CD0+1/(0.99*sd)) # Fator de Oswald
    K=1/(np.pi*Ar*e)  # Fator de arrasto induzido
    # Ângulo de ataque da asa
    alfaw=alfa+alfawr
    # Coeficientes de sustentação e arrasto
    CLw=CLwa*(alfaw-alfaw0) # Coeficiente de sustentação do conjunto asa-fuselagem
    CLT=CLTd*deltae+CLTa*(deltaT+alfaw*(1-depsilona)-alfawr-epsilon0)    # Coeficiente de sustentação da empenagem horizontal
    CL=CLw+CLT*ST/S    # Coeficiente de sustentação da aeronave completa
    CD=CD0+K*CL**2  # Coeficiente de arrasto da aeronave
    return CL,CLT,CD,CLw,depsilona,K,h0,Cm0,VT
# FIM DA FUNCAO

# ROTINA
# Definição das Constantes
m = 6300  # kg
h = 0.0   # Posição do CG em fração da corda média aerodinâmica (CMA)
g = 9.81 # m/s**2
S = 25.08  # Área da forma em planta da asa (m^2)
b = 15.85  # Envergadura (m)
cw = 1.716 # Corda média aerodinâmica da asa (m)
Gama = 0  # Enflexamento em 1/4 de corda (graus)
Gama = Gama*np.pi/180
zw = 0.45 # (coordenada z) braço de alavanca no eixo z da força aerodinâmica da asa (m)
alfawr = 1.0   # Angulo de incidência da asa
alfawr = alfawr*np.pi/180
ST = 7.79  # Area de referência da empenagem horizontal (m^2)
lt = 6.184 # Distância entre os pontos de 1/4 de corda da asa e da empenagem horizontal (m)
zT = -1.435    # Braço de alavanca em z da empenagem horizontal (m). Coordenada z do ponto de 1/4 da corda.
deltaT = 1.5  # Ângulo de incidência da empenagem horizontal (graus)
deltaT=deltaT*np.pi/180
Fd = 1.981 # Diâmetro da fuselagem (m)
ztau = 0.312    # Braço de alavanca em z do motor (m). Coordenada z da linha de ação da tração.
alfaT = 0 # Ângulo de incidência do motor (graus).
alfaT=alfaT*np.pi/180
#
# Entradas do cálculo de equilíbrio (variáveis independentes)
gamae=0   # Ângulo de trajetória no equilíbrio
Ve=97.74    # Velocidade no equilibrio [m/s] - 190 knots
he = 6562  # Altitude no equilíbrio [ft]
he = 0.3048*he # metros
DT = 0 # °C - variacao em relacao a atmosfera ISA
__,__,rhoe,__,__,__=ISA(he,DT)  # Densidade do ar no equilíbrio [kg/m3]
#
# Cálculo do ponto de equilíbrio
# Chute inicial
alfae=0
deltaee=0
CTe=0.5
X0=[alfae,deltaee,CTe]
# Uso da função fsolve para encontrar a solução de todos os coeficientes nulos
dados = (Ve,rhoe,gamae,alfaT,m,g,S,h,ztau,cw,b,lt,ST,zw,zT,Fd,Gama,alfawr,deltaT)
sol = fsolve(equacoes_equilibrio,X0,args=dados)
alfae=sol[0]
deltaee=sol[1]
CTe=sol[2]
#
# Parâmetros de desempenho e pós processamento
# Constantes
# Aerodinâmica da asa-fuselagem
CLwa=5.19 # Inclinação da curva CL-alfa do conjunto asa-fuselagem [1/rad]
CLwmax=1.37   # Máximo coeficiente de sustentação do conjunto asa-fuselagem
CD0=0.03  # Coeficiente de arrasto da aeronave completa para sustentação nula
#
# Aerodinâmica da cauda
CLTa=3.2  # Inclinação da curva CL-alfa da empenagem horizontal [1/rad]
# Pressão dinâmica
qe=0.5*rhoe*Ve**2
# Ângulo de ataque da asa
alfaw=alfae+alfawr
# Parâmetros aerodinâmicos
paraer=np.array([b, S, lt, cw, h, ST, zw, zT, Fd, Gama, alfawr, deltaT])
CL,CLT,CD,CLw,depsilona,K,h0,Cm0,VT=modelo_aerodinamico(alfae,deltaee,paraer)
# Razão sustentação arrasto
LD=CL/CD
# Tração
T=qe*S*CTe
# Sustentação
L=qe*S*CL
# Arrasto
D=qe*S*CD
# Parâmetros de desempenho
hn=h0+VT*(CLTa/CLwa)*(1-depsilona)  # ponto neutro de manche fixo
Kn=hn-h    # Margem estática de manche fixo
print("****************")
print("ENTRADAS")
print("****************")
print("Velocidade de equlíbrio: Ve = %5.2f m/s" % Ve)
print("Ângulo de trajetória de equlíbrio: gama_e = %5.2f graus" % (gamae*180/np.pi))
print("Altitude de equlíbrio: h_e = %5.2f m" % he)
print("****************")
print("CONDIÇÃO DE EQUILÍBRIO LONGITUDINAL")
print("****************")
print("CONTROLES")
print("Ângulo de deflexão do profundor no equilíbrio: deltae_e = %5.2f graus" % (deltaee*180/np.pi))
print("Coeficiente de tração no equilíbrio: CT_e = %5.2f" % CTe)
print("ESTADO")
print("Ângulo de ataque no equilíbrio: alfa_e = %5.2f graus" % (alfae*180/np.pi))
print("PARÂMETROS DE DESEMPENHO")
print("Ponto neutro de manche fixo: hn = %5.3f" % hn)
print("Margem estática de manche fixo: Kn = %5.3f" % Kn)
print("Razão sustentação arrasto: L/D = %5.3f" % LD)
print("OUTRAS INFORMAÇÕES")
print("Tração no equilíbrio: Te = %5.3f N" % T)
print("Sustentação no equilíbrio: Le = %5.3f N" % L)
print("Arrasto no equilíbrio: De = %5.3f N" % D)
print("Ângulo de ataque da asa: alfaw = %5.3f graus" % (alfaw*180/np.pi))
print("Coeficiente de sustentação: CL = %5.3f" % CL)
# FIM DO SCRIPT