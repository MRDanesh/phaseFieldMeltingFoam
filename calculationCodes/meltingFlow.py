import math as math

## Dimensionless values
Ri = 10;
Re=500;
Pr=7;
St=0.1;
thetaM = 0;
epsilon = 0.003;
alpha = 3333;
m=1;
##Bn=0.5;

## Constant dimensionals
rho = 1000;  #const
mu = 0.001;  #const
nu = mu/rho;    #const
Cp = 200;    #const
Tc = 300;   #const 
Th = 301;   #const 
Tm = 300;   #const
H = 0.8;  #const
g=10;   #const
deltaT = 1;     #const

Gr = Ri*Re**2
u = (Re*mu)/(rho*H)
kappa = nu/Pr;
beta = Gr*nu**2/(deltaT*g*(H**3));
L = St*Cp*deltaT; #Export
a = (epsilon*alpha*Cp*(Tm**2))/(L**2 * (H)); #Export
delta = epsilon*H/(math.sqrt(a));   #Export
tau = (delta**2)/(m*kappa);     #Export


print('Kappa:', kappa)
print ('Latent heat:', L)
print ('velocity:', u)
print ('Thermal Expansion:', beta)

print ('a:', a)
print ('delta:', delta)
print ('tau:', tau)
print ('time scale:', (H**2)/kappa)




#print (R*R/kappa)
##print (tau/rho)

