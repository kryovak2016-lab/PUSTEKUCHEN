import numpy as np,subprocess,os
from scipy.io import wavfile
O='/home/claude/work/out2/';os.makedirs(O,exist_ok=True)
def save(n,x,db=-3):
    x=x/np.abs(x).max()*10**(db/20);wavfile.write(O+n+'.wav',48000,(x*32767).astype('i2'))
    subprocess.run(['ffmpeg','-y','-v','quiet','-i',O+n+'.wav','-b:a','256k',O+n+'.mp3'])
    m=x.mean(1);S=np.abs(np.fft.rfft(m))**2;f=np.fft.rfftfreq(len(m),1/48000);d=np.abs(np.diff(m)).max()
    print(f'{n}: {len(x)/48000:.0f}s rms {20*np.log10(x.std()):.1f} >5k {10*np.log10(S[f>5000].sum()/S.sum()):.0f} dB >8k {10*np.log10(S[f>8000].sum()/S.sum()):.0f} maxstep {d:.3f}')
