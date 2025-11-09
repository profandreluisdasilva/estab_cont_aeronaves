import numpy as np
from dinamicaAviao import dinamicaAviao
def linearizar(Xe,Ue): 
    # Vento
    Uw=np.zeros(3)
    # Incrementos para calcular diferenças finitas das variáveis de estado
    dx = 0.0001
    inc = dx * np.eye(12)
    # Inicializa matriz A
    A = np.zeros([12,12])
    # Função de estado no equilíbrio
    fe = dinamicaAviao(0,Xe,Ue,Uw)
    # Calcula a matriz "A" a partir de diferenças finitas das variáveis de estado
    for j in range(12):
        f = dinamicaAviao(0,Xe + inc[:,j],Ue,Uw)
        A[:,j] = (f - fe) / dx  
    # Incrementos para calcular as diferenças finitas das variáveis de controle
    du = 0.0001
    inc = du * np.eye(4)
    # Inicializa matriz B
    B = np.zeros([12,4])
    # Calcula a matriz "B" a partir de diferenças finitas das variáveis de controle
    for j in range(4):
        f = dinamicaAviao(0,Xe,Ue + inc[:,j],Uw)
        B[:,j] = (f - fe) / du       
    # Incrementos para calcular as diferenças finitas das velocidades de vento
    du = 0.0001
    inc = du * np.eye(3)
    # Inicializa matriz Bw
    Bw = np.zeros([12,3])
    # Calcula a matriz "Bw" a partir de diferenças finitas das variáveis de controle
    for j in range(3):
        f = dinamicaAviao(0,Xe,Ue,inc[:,j])
        Bw[:,j] = (f - fe) / du   
    return A,B,Bw,fe