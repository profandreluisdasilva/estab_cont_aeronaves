import numpy as np
import parametros
from modelo_ambiental import ISA
from modeloAerodinamico import modeloAerodinamico
from modeloPropulsivo import modeloPropulsivo
    
def dinamicaAviao(t,X,U,Uw): 
    # Função que calcula o modelo de mecânica de voo de um avião corpo rígido
    # com variáveis de transalação no sistema de referência do corpo.
    # Prof. André Luís da Silva. UFSM. 2022.
    # Entradas
    # t: tempo
    # X: vetor de estado
    # U: vetor de controle
    # Uw: vetor de distúrbio (vento)
    # Saidas
    # Xp: derivada do vetor de estado
    # Detalhamento do estado (velocidade inercial no SRC):
    # X = [u v w p q r phi theta psi  x0 y0 H]'
    # Detalhamento do controle:
    # U = [dp de da dr]'
    # Detalhamento da perturbação (velocidade do vento escrita no SRC)
    # Uw = [uw vw ww]'
    #
    # Início do programa
    #
    # Obtém objeto de parâmetros de avião a partir do módulo de variáveis globais
    param=parametros.paraviao
    # Discrimina os parâmetros
    m=param.m;Ixx=param.Ixx;Iyy=param.Iyy;Izz=param.Izz;Ixz=param.Ixz;
    g=param.g;zF=param.zF;alphaF=param.alphaF;
    # Variáveis globais para cálculo da aerodinâmica não estacionária
    #global tm,am,bm
    # Extração as variáveis de estado
    u = X[0]
    v = X[1]
    w = X[2]
    p = X[3]
    q = X[4]
    r = X[5]
    phi = X[6]
    theta = X[7]
    psi = X[8]
    # x0 = X[9];y0 = X[10];
    H = X[11]
    # Controles
    dp = U[0]
    de = U[1]
    da = U[2]
    dr = U[3]
    # Distúrbio
    uw = Uw[0]
    vw = Uw[1]
    ww = Uw[2]
    ## Cálculo do modelo atmosférico
    __,_,rho,_,_,_ = ISA(H,0)
    # Vetor velocidade aerodinâmica
    ua=u-uw;va=v-vw;wa=w-ww;
    # Velocidade aerodinâmica, ângulos de ataque e derrapagem
    V=np.sqrt(ua**2+va**2+wa**2)
    alpha=np.arctan2(wa,ua)
    beta=np.arcsin(va/V)
    # Derivadas dos ângulos de ataque e derrapagem
    #alphap=(alpha-am)/(t-tm)
    #betap=(beta-bm)/(t-tm)
    #am=alpha;bm=beta;tm=t;
    alphap=0;betap=0;
    ## Forças e momentos aerodinâmicos
    # Modelo aerodinâmico
    L,D,Y,La,Ma,Na = modeloAerodinamico(V,rho,alpha,beta,p,q,r,de,da,dr,alphap,betap)
    ## Modelo propulsivo
    F = modeloPropulsivo(dp,rho)
    ## Dinâmica
    # Derivadas de V, alpha e beta
    up=(-D*np.cos(alpha)*np.cos(beta)+L*np.sin(alpha)+Y*np.cos(alpha)*np.sin(beta)+
        F*np.cos(alphaF)-m*g*np.sin(theta))/m-(q*w-r*v)
    vp=(-Y*np.cos(beta)-D*np.sin(beta)+m*g*np.cos(theta)*np.sin(phi))/m-(r*u-p*w)
    wp=(-L*np.cos(alpha)-D*np.cos(beta)*np.sin(alpha)+Y*np.sin(alpha)*np.sin(beta)-
        F*np.sin(alphaF)+m*g*np.cos(theta)*np.cos(phi))/m-(p*v-q*u)
    # Rotacao
    pp=((La-(q*r*(Izz-Iyy)-p*q*Ixz))/(Ixx-Ixz**2/Izz)+
       (Ixz*(Na-(p*q*(Iyy-Ixx)+q*r*Ixz)))/(Ixx*Izz-Ixz**2))
    qp=(Ma+F*(zF*np.cos(alphaF))-(p*r*(Ixx-Izz)+Ixz*p**2-Ixz*r**2))/Iyy
    rp=((Na-(p*q*(Iyy-Ixx)+q*r*Ixz))/(Izz-Ixz**2/Ixx)+
        (Ixz*(La-(q*r*(Izz-Iyy)-p*q*Ixz)))/(Ixx*Izz-Ixz**2))
    ## Cinemática
    # Translacao
    x0p=u*np.cos(psi)*np.cos(theta)+(np.sin(phi)*np.cos(psi)*np.sin(theta)-
        np.cos(phi)*np.sin(psi))*v+(np.cos(phi)*np.cos(psi)*np.sin(theta)+
        np.sin(phi)*np.sin(psi))*w
    y0p=u*np.sin(psi)*np.cos(theta)+(np.sin(phi)*np.sin(psi)*np.sin(theta)+
        np.cos(phi)*np.cos(psi))*v+(np.cos(phi)*np.sin(psi)*np.sin(theta)-
        np.sin(phi)*np.cos(psi))*w
    Hp =u*np.sin(theta)-v*np.sin(phi)*np.cos(theta)-w*np.cos(phi)*np.cos(theta)
    # Rotacao
    phip = p + (np.cos(phi) * r + q * np.sin(phi)) * np.tan(theta)
    thetap = np.cos(phi) * q - r * np.sin(phi)
    psip = (1/np.cos(theta)) * (np.cos(phi) * r + q * np.sin(phi))
    ## Cria a saida
    Xp = np.array([up,vp,wp,pp,qp,rp,phip,thetap,psip,x0p,y0p,Hp])
    return Xp