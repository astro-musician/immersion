from .parameters import *

LCDM_planck = LambdaCDM(
    H0=LCDM_parameters['H0'],
    Om0=LCDM_parameters['Om0'],
    Ode0=LCDM_parameters['Ode0'],
    Tcmb0=LCDM_parameters['Tcmb0'],
    Ob0=LCDM_parameters['Ob0']
)

w0waCDM_planck = w0waCDM(
    H0=w0waCDM_parameters['H0'],
    Om0=w0waCDM_parameters['Om0'],
    Ode0=w0waCDM_parameters['Ode0'],
    Tcmb0=w0waCDM_parameters['Tcmb0'],
    Ob0=w0waCDM_parameters['Ob0'],
    w0=w0waCDM_parameters['w0'],
    wa=w0waCDM_parameters['wa']
)

CDM_planck = LambdaCDM(
    H0=CDM_parameters['H0'],
    Om0=CDM_parameters['Om0'],
    Ode0=CDM_parameters['Ode0'],
    Tcmb0=CDM_parameters['Tcmb0'],
    Ob0=CDM_parameters['Ob0']
)

EdS = LambdaCDM(
    H0=EdS_parameters['H0'],
    Om0=1,
    Ode0=0,
    Tcmb0=0,
    Ob0=EdS_parameters['Ob0']
)

dS = LambdaCDM(
    H0=dS_parameters['H0'],
    Om0=dS_parameters['Om0'],
    Ode0=dS_parameters['Ode0'],
    Tcmb0=dS_parameters['Tcmb0']
)