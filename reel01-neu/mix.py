import subprocess
T={'falsch': 1.429, 'klar': 2.429, 'zwanzig': 4.0, 'aber': 6.286, 'morgens': 7.429, 'abends': 8.214, 'genau': 8.786, 'und': 10.571, 'dreissig': 13.286, 'plus': 14.5, 'doppelt': 16.071, 'also': 17.786, 'beide': 18.286, 'schauen': 19.75, 'ertrag': 21.357, 'morgen': 24.214, 'nrw': 25.071, 'staunen': 26.071, 'schick': 28.393}
ST=30.421; DUR=32.77
ev=[('logo',0,-14),('wisch',T['falsch'],-20),('slam',T['klar']+.05,-16)]
ev+=[('tick',T['zwanzig']-.1+k*.12,-20) for k in range(6)]
ev+=[('wisch',T['aber'],-20),('slam',T['aber']+.3,-16)]
ev+=[('pop',T['aber']+.5+k*.14,-18) for k in range(6)]+[('pop',T['abends']-.1+k*.14,-18) for k in range(6)]
ev+=[('wisch',T['genau'],-20),('slam',T['und']+.3,-16)]+[('tick',T['dreissig']-1.2+k*.15,-20) for k in range(8)]
ev+=[('wisch',T['plus'],-20),('wisch',T['doppelt']-.3,-20),('pop',T['doppelt']+.6,-18)]
ev+=[('pop',T['also'],-18),('wisch',T['beide']-.1,-20),('pop',T['schauen']-.1,-18),('slam',T['ertrag']+.2,-16)]
ev+=[('pop',T['morgen'],-18),('slam',T['nrw']+.15,-16),('wisch',T['staunen'],-20),('slam',T['schick']+.3,-16)]
ev+=[('stempel',ST+.43,-8),('wisch',ST+2.0,-20)]
inp=['-i','voice.mp3','-i','claim.mp3'];fl=['[0]adelay=0:all=1[v]',f'[1]adelay={int((ST+.55)*1000)}:all=1[c]'];lab=['[v]','[c]']
for i,(f,t,db) in enumerate(ev):
    inp+=['-i',f'sfx/{f}.wav']; fl.append(f'[{i+2}]volume={db}dB,adelay={int(t*1000)}:all=1[a{i}]'); lab.append(f'[a{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=11[o]')
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',';'.join(fl),'-map','[o]','-ar','48000','mix.wav'],check=True)
