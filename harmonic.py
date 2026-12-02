# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 10:03:15 2026

@author: Bernardo
"""

from matplotlib import pyplot as pp
import numpy as np

#conditions
m = 2 
k = 3
y0 = 2
v0 = 0
tmin = 0
tmax = 20
h = 0.01 #time step size

#C2=0 #no damping
C = np.sqrt((4*k)/m) #critically damped 
#C = np.sqrt((.5*k)/m) #underdamped
#C = np.sqrt((8*k)/m) #overdamped 

t = np.arange (tmin, tmax + h,h)

y = [y0]
v = [v0]
y[0] = y0
v[0] = v0

for i in range(len(t)-1):
    dydt = v[i]
    dvdt = -C*v[i] - (k/m)*y[i]
    y.append(y[-1] + h*dydt)
    v.append(v[-1] + h*dvdt)
    
pp.plot(t,y)
pp.xlabel("Time t (s)")
pp.ylabel("Position y (m)")
pp.title(f"Damped Oscillator (C= {C:.3f} k/m)")
pp.grid()
pp.savefig(f"harmonic_{C}.png")
