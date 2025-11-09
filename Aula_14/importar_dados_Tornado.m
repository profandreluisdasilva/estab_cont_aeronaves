%% Script para importar coeficientes do Tornado
% Carrega o arquivo de resultados do Tornado
res=load('exemploaula14-Cx.mat'); % INSERIR O NOME DO ARQUIVO AQUI
% Extrai os campos de interesse
CL0=res.results.CL;
CD0=res.results.CD;
Cm0=res.results.Cm;
CLa=res.results.CL_a;
CDa=res.results.CD_a;
Cma=res.results.Cm_a;
CYb=res.results.CC_b;
Clb=res.results.Cl_b;
Cnb=res.results.Cn_b;
CYp=res.results.CC_P;
Clp=res.results.Cl_P;
Cnp=res.results.Cn_P;
CLq=res.results.CL_Q;
CDq=res.results.CD_Q;
Cmq=res.results.Cm_Q;
CYr=res.results.CC_R;
Clr=res.results.Cl_R;
Cnr=res.results.Cn_R;
CLde=sum(res.results.CL_d(3:4));
CDde=sum(res.results.CD_d(3:4));
CYda=sum(res.results.CC_d(1:2));
CYdr=sum(res.results.CC_d(5:6));
Clda=sum(res.results.Cl_d(1:2));
Cldr=sum(res.results.Cl_d(5:6));
Cmde=sum(res.results.Cm_d(3:4));
Cnda=sum(res.results.Cn_d(1:2));
Cndr=sum(res.results.Cn_d(5:6));
% Muda os sinais dos coeficientes onde isso eh necessario para ficar
% coerente com a notacao da disciplina
CYb=-CYb;CYp=-CYp;CYr=-CYr;Clb=-Clb;Cnb=-Cnb;
Cnp=-Cnp;Clda=-Clda;Cnda=-Cnda;Cldr=-Cldr;

% Mostra os resultados
fprintf('CL0 = %f\n',CL0);
fprintf('CLa = %f\n',CLa);
fprintf('CLq = %f\n',CLq);
fprintf('CD0 = %f\n',CD0);
fprintf('CDa = %f\n',CDa);
fprintf('CDq = %f\n',CDq);
fprintf('Cm0 = %f\n',Cm0);
fprintf('Cma = %f\n',Cma);
fprintf('Cmq = %f\n',Cmq);
fprintf('CLde = %f\n',CLde);
fprintf('CDde = %f\n',CDde);
fprintf('Cmde = %f\n',Cmde);
fprintf('CYb = %f\n',CYb);
fprintf('CYp = %f\n',CYp);
fprintf('CYr = %f\n',CYr);
fprintf('Clb = %f\n',Clb);
fprintf('Clp = %f\n',Clp);
fprintf('Clr = %f\n',Clr);
fprintf('Cnb = %f\n',Cnb);
fprintf('Cnp = %f\n',Cnp);
fprintf('Cnr = %f\n',Cnr);
fprintf('CYda = %f\n',CYda);
fprintf('CYdr = %f\n',CYdr);
fprintf('Clda = %f\n',Clda);
fprintf('Cldr = %f\n',Cldr);
fprintf('Cnda = %f\n',Cnda);
fprintf('Cndr = %f\n',Cndr);
%% Diferenca percentual
% Valores de referencia
rCL0=0.382;	rCLa=6.29;	
rCLq=14.6;	rCLap=4.04;	
rCD0=0.0252;rCDa=0.201;	
rCDq=0.281;rCm0=0.0622;	
rCma=-3.63;rCmq=-45.5;	
rCmap=-16.5;rCLde=0.3891;	
rCDde=0.0126;rCmde=-1.598;	
rCYb=0.785;rCYp=-0.0794;
rCYr=0.572;rCYbp=0.0214;
rClb=-0.121;rClp=-0.522;
rClr=0.254;rClbp=0.0035;
rCnb=0.174;rCnp=-0.0587;
rCnr=-0.277;rCnbp=0.0098;
rCYda=0.0094;rCYdr=-0.303;
rClda=-0.1784;rCldr=-0.0464;
rCnda=0.008;rCndr=-0.1594;

% Diferencas percentuais
dCL0=100*(CL0-rCL0)/rCL0;
dCLa=100*(CLa-rCLa)/rCLa;	
dCLq=100*(CLq-rCLq)/rCLq;	
dCD0=100*(CD0-rCD0)/rCD0;
dCDa=100*(CDa-rCDa)/rCDa;	
dCDq=100*(CDq-rCDq)/rCDq;
dCm0=100*(Cm0-rCm0)/rCm0;	
dCma=100*(Cma-rCma)/rCma;
dCmq=100*(Cmq-rCmq)/rCmq;	
dCLde=100*(CLde-rCLde)/rCLde;	
dCDde=100*(CDde-rCDde)/rCDde;
dCmde=100*(Cmde-rCmde)/rCmde;	
dCYb=100*(CYb-rCYb)/rCYb;
dCYp=100*(CYp-rCYp)/rCYp;
dCYr=100*(CYr-rCYr)/rCYr;
dClb=100*(Clb-rClb)/rClb;
dClp=100*(Clp-rClp)/rClp;
dClr=100*(Clr-rClr)/rClr;
dCnb=100*(Cnb-rCnb)/rCnb;
dCnp=100*(Cnp-rCnp)/rCnp;
dCnr=100*(Cnr-rCnr)/rCnr;
dCYda=100*(CYda-rCYda)/rCYda;
dCYdr=100*(CYdr-rCYdr)/rCYdr;
dClda=100*(Clda-rClda)/rClda;
dCldr=100*(Cldr-rCldr)/rCldr;
dCnda=100*(Cnda-rCnda)/rCnda;
dCndr=100*(Cndr-rCndr)/rCndr;

fprintf('dCL0 = %f\n',dCL0);
fprintf('dCLa = %f\n',dCLa);
fprintf('dCLq = %f\n',dCLq);
fprintf('dCD0 = %f\n',dCD0);
fprintf('dCDa = %f\n',dCDa);
fprintf('dCDq = %f\n',dCDq);
fprintf('dCm0 = %f\n',dCm0);
fprintf('dCma = %f\n',dCma);
fprintf('dCmq = %f\n',dCmq);
fprintf('dCLde = %f\n',dCLde);
fprintf('dCDde = %f\n',dCDde);
fprintf('dCmde = %f\n',dCmde);
fprintf('dCYb = %f\n',dCYb);
fprintf('dCYp = %f\n',dCYp);
fprintf('dCYr = %f\n',dCYr);
fprintf('dClb = %f\n',dClb);
fprintf('dClp = %f\n',dClp);
fprintf('dClr = %f\n',dClr);
fprintf('dCnb = %f\n',dCnb);
fprintf('dCnp = %f\n',dCnp);
fprintf('dCnr = %f\n',dCnr);
fprintf('dCYda = %f\n',dCYda);
fprintf('dCYdr = %f\n',dCYdr);
fprintf('dClda = %f\n',dClda);
fprintf('dCldr = %f\n',dCldr);
fprintf('dCnda = %f\n',dCnda);
fprintf('dCndr = %f\n',dCndr);