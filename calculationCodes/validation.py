import math as math

## Dimensionless values
Ra=10**5;
Pr=1000;
St=0.1;
thetaM = 0.5;
epsilon = 0.004;
alpha = St/epsilon;
m=1;
##Bn=0.5;

## Constant dimensionals
rho = 1;  #const
mu = 0.001;  #const
nu = mu/rho;    #const
Cp = 200;    #const
Tc = 0;   #const 
kappa = nu/Pr;

H = 1;  #const
g=1;   #const
beta = 10**-4;     #const
deltaT = Ra*nu*kappa/(beta*g*(H**3));
Th = deltaT + Tc; # Export
Tm = thetaM*deltaT + Tc; #Export
L = St*Cp*deltaT; #Export
a = (epsilon*alpha*Cp*(Tm**2))/(L**2 * (H)); #Export
delta = epsilon*H/(math.sqrt(a));   #Export
tau = (delta**2)/(m*kappa);     #Export


print('Kappa:', kappa)
print ('hot temperature:', Th)
print ('melting temperature:',Tm)
print ('Latent heat:', L)
print ('a:', a)
print ('delta:', delta)
print ('tau:', tau)
print ('time scale:', (H**2)/kappa)




#print (R*R/kappa)
##print (tau/rho)

