# -*- coding: utf-8 -*-
"""
Módulo para definições de parâmetros de aviões
"""
#
# Classe para armazenar parametros de um aviao generico
class Param_Aviao:
    # Parâmetros gerais
    g=0;m=0; Ixx=0; Iyy=0; Izz=0; Ixz=0; Cbarw=0; bw=0; Sw=0; alphaF=0
    # Parâmetros do modelo aerodinâmico
    Vinf=0; H0=0; CL0=0; CD0=0; Cm0=0; CDa=0; CLa=0; CLap=0; Cma=0; 
    Cmap=0; CDq=0; CLq=0; Cmq=0; Cyb=0; Cybp=0; Clb=0; Clbp=0; Cnb=0;
    Cnbp=0; Cyp=0; Clp=0; Cnp=0; Cyr=0; Clr=0; Cnr=0; CDde=0; CLde=0; 
    Cmde=0; Cyda=0; Clda=0; Cnda=0; Cydr=0; Cldr=0; Cndr=0;
    # Parâmetros do modelo propulsivo em uma dada condição de cruzeiro
    zF=0; Tmaxi=0; nv=0; Vi=0; rhoi=0; nrho=0;
#
# Funcao que armazena os parametros do aviao conceitual 
def parametros_aviao_conceitual():    
    par=Param_Aviao()   # Define o objeto
    # Insere os valores associados ao aviao conceitual
    par.g=9.80665; # m/s^2
    par.m = 45000 # Kg
    par.Ixx = 0.554e6 # Kg.m^2
    par.Iyy = 2.53e6 # Kg.m^2
    par.Izz = 3.01e6 # Kg.m^2
    par.Ixz = 1.06e5 # Kg.m^2
    par.Cbarw = 3.666 # m
    par.bw = 28.42 # m
    par.Sw = 95 # m^2
    par.alphaF = 0 # rad
    par.Vinf=224.6 # m/s
    par.H0=10000 # m
    par.CL0=0.382 # adm
    par.CD0=0.0252 # adm
    par.Cm0=0.0622  # adm
    par.CDa=0.201 # 1/rad
    par.CLa=6.29 # 1/rad
    par.CLap=4.04 # 1/rad
    par.Cma=-3.63 #1/rad
    par.Cmap=-16.5 #1/rad
    par.CDq=.281 #1/rad
    par.CLq=14.6 # 1/rad
    par.Cmq=-45.5 # 1/rad
    par.Cyb=0.785 # 1/rad
    par.Cybp=0.0214 # 1/rad
    par.Clb=-0.121 # 1/rad
    par.Clbp=0.0035 # 1/rad
    par.Cnb=0.174 # 1/rad
    par.Cnbp=0.0098 # 1/rad
    par.Cyp=-0.0794 # 1/rad
    par.Clp=-0.522 # 1/rad
    par.Cnp=-0.0587 # 1/rad
    par.Cyr=0.572 # 1/rad
    par.Clr=0.254 # 1/rad
    par.Cnr=-0.277 # 1/rad
    par.CDde=0.0095+0.0031 # 1/rad
    par.CLde=0.292+0.0971 # 1/rad
    par.Cmde=-1.2-.398 # 1/rad
    par.Cyda=0.00855+0.000875 # 1/rad
    par.Clda=-0.127-0.0514 # 1/rad
    par.Cnda=0.0059+0.00213 # 1/rad
    par.Cydr=-0.224-0.079 # 1/rad
    par.Cldr=-0.0286-0.0178 # 1/rad
    par.Cndr=-0.114-0.0454 # 1/rad
    par.zF = 1.42 # m
    par.Fmaxi = 70e3 # N
    par.nv=0 # adm
    par.Vi=200 # m/s
    par.rhoi = 0.41271 # Kg/m^2
    par.nrho=0.775 # adm
    return par
#
