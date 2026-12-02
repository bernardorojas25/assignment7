# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 19:29:58 2026

@author: Bernardo
"""

from matplotlib import pyplot as pp
import numpy as np

#conditions
m = 70 #kg
P = 400 #W
v0 = 4 #m/s
#CD = 0.9
#A = 0.33 #m^2
#rho = 1.2 #kg/m^3
#eta = 2e-5 #Pa*s
#h = 2 #m

#time
tmin = 0 #sec
tmax = 200 #sec
dt = 0.1 #time step

t = np.arange(tmin, tmax + dt, dt)

#initial conditions
v=[v0]

#euler method
for i in range(len(t)-1):
    #drag = 0.5 * rho * CD * A * v[i]**2
    #stokes = eta * A * (v[i]/h)
    dvdt = P / (m*v[i]) #- drag/m - stokes/m
    v.append(v[-1] + dt*dvdt)
    
#plotting
pp.plot(t,v)
pp.xlabel("Time t (s)")
pp.ylabel("Velocity v (m/s)")
pp.title("Cyclist Without Drag")
pp.grid()
pp.savefig("bicycle.png")
