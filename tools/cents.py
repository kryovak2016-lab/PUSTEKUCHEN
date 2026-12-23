import numpy as np
def cents(s,f):
    # independent: highest FFT peak within +-1.6 semitones of the note and its overtones, interpolated (no phase, no aliasing)
    n=len(s);Z=2**19;S=np.log(np.abs(np.fft.rfft(s*np.blackman(n),Z))+1e-12);r=48000/Z;num=den=0
    for h in(1,2,3):
        a,b=int(f*h*.91/r),int(f*h*1.1/r);i=a+int(S[a:b].argmax());d=(S[i-1]-S[i+1])/(2*(S[i-1]-2*S[i]+S[i+1]));w=np.exp(2*S[i]);num+=w*1200*np.log2((i+d)*r/h/f);den+=w
    return float(num/den)
