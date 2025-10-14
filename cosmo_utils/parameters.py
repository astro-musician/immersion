from .dependencies import *

H0_planck = 67.66*u.km/u.s/u.Mpc
Om0_planck = 0.311
Ode0_planck = 0.689
Ob0_planck = 0.0489
Tcmb0 = 2.72*u.K

EdS_parameters = {
    'H0':H0_planck,
    'Om0':1,
    'Ode0':0,
    'Tcmb0':0,
    'Ob0':Ob0_planck
}

dS_parameters = {
    'H0':H0_planck,
    'Om0':0,
    'Ode0':1,
    'Tcmb0':0
}

LCDM_parameters = {
    'H0':H0_planck,
    'Om0':Om0_planck,
    'Ode0':Ode0_planck,
    'Tcmb0':Tcmb0,
    'Ob0':Ob0_planck
}

CDM_parameters = {
    'H0':H0_planck,
    'Om0':Om0_planck,
    'Ode0':0,
    'Tcmb0':Tcmb0,
    'Ob0':Ob0_planck
}

w0waCDM_parameters = {
    'H0':H0_planck,
    'Om0':Om0_planck,
    'Ode0':Ode0_planck,
    'Tcmb0':Tcmb0,
    'Ob0':Ob0_planck,
    'w0':-0.87,
    'wa':-0.42
}