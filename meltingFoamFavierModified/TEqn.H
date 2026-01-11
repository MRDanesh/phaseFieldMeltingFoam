// Solve the energy equation

volScalarField p_gl = pow(gl, 3) * (10 - 15 * gl + 6 * pow(gl, 2));

fvScalarMatrix TEqn
(
    fvm::ddt(T)+fvm::div(phi,T)-fvm::laplacian(kappa,T)+(L/Cp)*(fvc::ddt(p_gl))
);
