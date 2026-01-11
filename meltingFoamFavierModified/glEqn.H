
volScalarField p_gl_dgl = 3*pow(gl,2)*(10-15*gl+6*pow(gl,2)) + pow(gl,3)*(-15+12*gl);
volScalarField g_gl_dgl = 2*gl*pow(1-gl,2)- 2*pow(gl,2)*(1-gl);
volScalarField QT = L*(T-Tmelt)/(pow(Tmelt,2));

fvScalarMatrix glEqn
(
    tau_gl*fvm::ddt(gl)-fvm::laplacian(pow(delta, 2),gl)-QT*p_gl_dgl + (1/(4*a))*g_gl_dgl
);
