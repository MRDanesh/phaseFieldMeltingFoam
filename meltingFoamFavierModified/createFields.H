#include "createRDeltaT.H"

Info<< "Reading transportProperties\n" << endl;

IOdictionary transportProperties
(
    IOobject
    (
        "transportProperties",						// Reading properties from transportProperties file
        runTime.constant(),							// It means the transportProperties file is in constant Foulder
        mesh,
        IOobject::MUST_READ_IF_MODIFIED,
        IOobject::NO_WRITE
    )
);

Info<< "Reading field p\n" << endl;
volScalarField p
(
    IOobject
    (
        "p",
        runTime.timeName(),
        mesh,
        IOobject::MUST_READ,
        IOobject::AUTO_WRITE
    ),
    mesh
);

Info<< "Reading field U\n" << endl;
volVectorField U
(
    IOobject
    (
        "U",
        runTime.timeName(),
        mesh,
        IOobject::MUST_READ,
        IOobject::AUTO_WRITE
    ),
    mesh
);

// Temperature Field
volScalarField T
(
   IOobject
  (
       "T",
       runTime.timeName(),
       mesh,
       IOobject::MUST_READ,
       IOobject::AUTO_WRITE
  ),
   mesh
);
//

// Thermal Diffusivity
dimensionedScalar kappa
(
    transportProperties.lookup("kappa")
);
//

// Thermal Diffusivity
dimensionedScalar Cp
(
    transportProperties.lookup("Cp")
);
//

// Thermal Expansion
dimensionedScalar beta
(
    transportProperties.lookup("beta")
);
//

// Reference Temperature
dimensionedScalar Tref
(
    transportProperties.lookup("Tref")
);
//

// Gravity
#include "readGravitationalAcceleration.H"

// For PCM solver

volScalarField gl
(
  IOobject
  (
  "gl",
  runTime.timeName(),
  mesh,
  IOobject::MUST_READ,
  IOobject::AUTO_WRITE
  ),
  mesh
);



dimensionedScalar Tmelt
(
  transportProperties.lookup("Tmelt")
);

dimensionedScalar L
(
  transportProperties.lookup("L")
);

dimensionedScalar tau_gl
(
  transportProperties.lookup("tau_gl")
);

dimensionedScalar a
(
  transportProperties.lookup("a")
);

dimensionedScalar delta
(
  transportProperties.lookup("delta")
);

dimensionedScalar eta
(
  transportProperties.lookup("eta")
);






#include "createPhi.H"


label pRefCell = 0;
scalar pRefValue = 0.0;
setRefCell(p, pimple.dict(), pRefCell, pRefValue);
mesh.setFluxRequired(p.name());


singlePhaseTransportModel laminarTransport(U, phi);

autoPtr<incompressible::turbulenceModel> turbulence
(
    incompressible::turbulenceModel::New(U, phi, laminarTransport)
);

#include "createMRF.H"
#include "createFvOptions.H"
