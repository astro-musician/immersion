from .dependencies import *
from astropy.cosmology import Cosmology

def Rdelta(cosmo:Cosmology,delta,M:u.Quantity,z,mode='critical'):
    """
    cosmo : Cosmological model from astropy.cosmology
    delta : Mean density of the sphere over cosmological critical density (mode='critical') or mean matter density (mode='matter')
    M : Mass of the sphere (by default in solar masses)
    z : redshift
    mode : Determines whether the sphere density is compared to the critical density ('critical') or to the mean matter density ('matter')
    """
    if not type(M)==u.Quantity:
        M = M*u.solMass
    H_factor = (mode=='critical')+(mode=='matter')*cosmo.Om(z)
    return ( (2*G*M/(delta*(H_factor*cosmo.H(z))**2))**(1/3) ).to(u.kpc)

def R200(cosmo:Cosmology,M:u.Quantity,z,mode='critical'):
    """
    cosmo : Cosmological model from astropy.cosmology
    M : Mass of the sphere (by default in solar masses)
    z : redshift
    mode : Determines whether the sphere density is 200 times the critical density ('critical') or the mean matter density ('matter')
    """
    return Rdelta(cosmo,200,M,z,mode=mode)