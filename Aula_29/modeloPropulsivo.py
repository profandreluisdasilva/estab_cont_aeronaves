import parametros  

def modeloPropulsivo(dp,rho): 
    # Função para cálculo de modelo propulsivo de motor turbofan
    # Entradas
    # dp: posição da manete de combustível [0, 1]
    # rho: densidade do ar atmosférico [kg/m3]
    # Saída
    # F: tração dos motores [N]    
    ##
    # Obtém objeto de parâmetros de avião a partir do módulo de variáveis globais
    param=parametros.paraviao
    # Discrimina os parâmetros
    Fmaxi=param.Fmaxi;rhoi=param.rhoi; nrho=param.nrho;
    # Força propulsiva
    F = dp * Fmaxi * (rho / rhoi) ** nrho
    return F