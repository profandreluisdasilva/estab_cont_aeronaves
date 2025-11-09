import parametros

def modeloAerodinamico(V,rho,alpha,beta,p,q,r,delta_e,delta_a,delta_r,alphap,betap): 
    # Calcula um modelo aerodinâmico pelo método de derivadas de estabilidade e
    # controle.
    # Prof. Andre Luis da Silva. UFSM. 2022
    # Entradas
    # V: velocidade aerodinâmica [m/s]
    # rho: densidade do ar [kg/m3]
    # alpha: ângulo de ataque [rad]
    # beta: ângulo de derrapagem [rad]
    # p: velocidade de rolamento [rad/s]
    # q: velocidade de arfagem [rad/s]
    # r: velocidade de guinada [rad/s]
    # delta_e: ângulo de deflexão do profundor [rad]
    # delta_a: ângulo de deflexão do aileron [rad]
    # delta_r: ângulo de deflexão do leme [rad]
    # Saídas
    # L: Força sustenação [N]
    # D: Força de arrasto [N]
    # Y: Força lateral [N]
    # La: Momento de rolamento [N.m]
    # Ma: Momento de arfagem [N.m]
    # Na: Momento de guinada [N.m]
    #
    # Obtém objeto de parâmetros de avião a partir do módulo de variáveis globais
    param=parametros.paraviao
    # Parametros gerais
    Sw=param.Sw;Cbarw=param.Cbarw;bw=param.bw;Vinf=param.Vinf;
    ## Parâmetros do modelo aerodinâmico
    # Derivadas de estabilidade e controle
    CL0=param.CL0; CD0=param.CD0; Cm0=param.Cm0; CDa=param.CDa
    CLa=param.CLa; Cma=param.Cma; CDq=param.CDq; CLq=param.CLq;CLap=param.CLap;
    Cmq=param.Cmq; Cyb=param.Cyb; Clb=param.Clb; Cnb=param.Cnb;Cmap=param.Cmap; 
    Cyp=param.Cyp; Clp=param.Clp; Cnp=param.Cnp; Cyr=param.Cyr;Cybp=param.Cybp; 
    Clr=param.Clr; Cnr=param.Cnr; CDde=param.CDde;Clbp=param.Clbp;Cnbp=param.Cnbp;
    CLde=param.CLde; Cmde=param.Cmde; Cyda=param.Cyda; Clda=param.Clda
    Cnda=param.Cnda; Cydr=param.Cydr; Cldr=param.Cldr; Cndr=param.Cndr;
    ## Pressão Dinâmica
    qdyn = 0.5 * rho * V ** 2
    ## Cálculo das forças e momentos
    # Força de sustentação
    CL=CL0+CLa*alpha+(CLq*q+CLap*alphap)*Cbarw/(2*Vinf)+CLde*delta_e
    L = qdyn * Sw * CL
    # Força de arrasto
    CD=CD0+ CDa * alpha + CDq * q * Cbarw / (2 * Vinf) + CDde * delta_e
    D = qdyn * Sw * CD
    # Força lateral
    CY=Cyb*beta+(Cyp*p+Cyr*r+Cybp*betap)*bw/(2*Vinf)+Cyda*delta_a+Cydr*delta_r
    Y = qdyn * Sw * CY
    # Momento de rolamento
    Cl=Clb*beta+(Clp*p+Clr*r+Clbp*betap)*bw/(2*Vinf)+Clda*delta_a+Cldr*delta_r
    La = qdyn * Sw * bw * Cl
    # Momento de arfagem
    Cm=Cm0+Cma*alpha+(Cmq*q+Cmap*alphap)*Cbarw/(2*Vinf)+Cmde*delta_e
    Ma = qdyn * Sw * Cbarw * Cm
    # Momento de guinada
    Cn=Cnb*beta+(Cnp*p+Cnr*r+Cnbp*betap)*bw/(2*Vinf)+Cnda*delta_a+Cndr*delta_r
    Na = qdyn * Sw * bw * Cn
    return L,D,Y,La,Ma,Na