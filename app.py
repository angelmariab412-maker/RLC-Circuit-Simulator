import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

V = st.slider("Source Voltage (V)", min_value=0.0, max_value=100.0, value=10.0)
f = st.slider("Frequency (Hz)", min_value=0.0, max_value=500.0, value=50.0)
R = st.number_input("Resistance (Ω)", value=10.0)
L = st.number_input("Inductance (H)", value=0.1)
C = st.number_input("Capacitance (F)", value=0.0)

if R<0 or L<0 or C<0:
    st.warning("Values cannot be negative")
elif f<=0:
    st.warning("Frequency cannot be negative")
else:
    Zr=R
    if L>0:
        Zl=1j*2*np.pi*f*L
    else:
        Zl=0
    if C>0:
        Zc=-1j/(2*np.pi*f*C)
    else:
        Zc=0
    Z=Zr+Zl+Zc
    
    if abs(Z) == 0:
        st.warning("Total impedance is 0! Current is theoretically infinite ⚡")
        I = None
    else:
        I = V / Z

    if I is not None:
        Vr=I*Zr
        Vl=I*Zl
        Vc=I*Zc
    st.subheader("Results")
    st.write(f"Total Impedance Z={Z:.2f}")
    if I is not None:
        st.write(f"Current I={abs(I):.2f}  ∠ {np.angle(I, deg=True):.2f}°")
        st.write(f"Volatage across resistor R ={abs(Vr):.2f} ∠ {np.angle(Vr):.2f}")
        st.write(f"Volatage across inductor L ={abs(Vl):.2f} ∠ {np.angle(Vl):.2f}")
        st.write(f"Volatage across capacitor C ={abs(Vc):.2f} ∠ {np.angle(Vc):.2f}")
        
        
    if I is not None:
        T=1/f
        t=np.linspace(0,T*2,1000)
        it=abs(I)*np.sin(2*np.pi*f*t+np.angle(I))
        vt=V*np.sin(2*np.pi*f*t)
        fig,ax= plt.subplots()
        ax.plot(t,it,label="Current")
        ax.plot(t,vt,label="Voltage")
        ax.set_xlabel("Time(s)")
        ax.legend()
        st.pyplot(fig)
        
        fig2,ax2=plt.subplots()
        ax2.quiver(0,0,np.real(Vr),np.imag(Vr),angles='xy',scale_units='xy',scale=1,color='m',label="Vr")
        ax2.quiver(0,0,np.real(Vl),np.imag(Vl),angles='xy',scale_units='xy',scale=1,color='b',label="Vl")
        ax2.quiver(0,0,np.real(Vc),np.imag(Vc),angles='xy',scale_units='xy',scale=1,color='g',label="Vc")
        ax2.set_xlabel("Real axis")
        ax2.set_ylabel("Imaginary axis")
        ax2.legend()
        ax2.axis("equal")
        ax2.grid(True)
        st.pyplot(fig2)
