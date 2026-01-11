import math as math

## Dimensionless values
Ra=10**7;
Ra_e_0 = 1000;  # Effective initial Rayleigh number
Pr=1;
St=10;
thetaM = 0.05;
epsilon = 0.003;
alpha = St/epsilon;
m=1;
##Bn=0.5;

## Constant dimensionals
rho = 1000;  #const
mu = 0.001;  #const
nu = mu/rho;    #const
Cp = 200;    #const
Tc = 300;   #const 
kappa = nu/Pr;

H = 0.1;  #const
g=10;   #const
beta = 10**-4;     #const
deltaT = Ra*nu*kappa/(beta*g*(H**3));
Th = deltaT + Tc; # Export
Tm = thetaM*deltaT + Tc; #Export
L = St*Cp*deltaT; #Export
a = (epsilon*alpha*Cp*(Tm**2))/(L**2 * (H)); #Export
delta = epsilon*H/(math.sqrt(a));   #Export
tau = (delta**2)/(m*kappa);     #Export
h0 = (Ra_e_0/(Ra*(1-thetaM)))**(1/3);


print('Kappa:', kappa)
print ('hot temperature:', Th)
print ('melting temperature:',Tm)
print ('Latent heat:', L)
print ('a:', a)
print ('delta:', delta)
print ('tau:', tau)
print ('time scale:', (H**2)/kappa)
print ('initial height:', h0)




#print (R*R/kappa)
##print (tau/rho)

