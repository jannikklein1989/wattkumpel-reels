import subprocess
T={'falsch': 1.429, 'klar': 2.429, 'zwanzig': 4.0, 'aber': 6.286, 'morgens': 7.429, 'abends': 8.214, 'genau': 8.786, 'und': 10.571, 'dreissig': 13.286, 'plus': 14.5, 'doppelt': 16.071, 'also': 17.786, 'nrw': 25.071, 'schick': 28.393}
ST=30.421; DUR=round(ST+2.7+0.35,2)
ev=[('logo',0,-14),('slam',T['klar']+.05,-18)]+[('tick',T['zwanzig']+k*.15,-22) for k in range(3)]
ev+=[('pop',T['aber']+.5,-20),('pop',T['abends'],-20)]
ev+=[('slam',T['und']+.05,-18)]+[('tick',T['dreissig']-.6+k*.2,-22) for k in range(3)]
ev+=[('wisch',T['doppelt']-.3,-22),('pop',T['also'],-20),('slam',T['nrw'],-18),('pop',T['schick'],-20),('stempel',ST+1.23,-8)]
inp=['-i','voice.mp3','-i','claim2.mp3'];fl=['[0]adelay=0:all=1[v]',f'[1]adelay={int((ST+.15)*1000)}:all=1[c]'];lab=['[v]','[c]']
for i,(f,t,db) in enumerate(ev):
    inp+=['-i',f'sfx/{f}.wav']; fl.append(f'[{i+2}]volume={db}dB,adelay={int(t*1000)}:all=1[a{i}]'); lab.append(f'[a{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{DUR},volume=19dB,aresample=192000,alimiter=limit=0.8:attack=1:release=60:level=0,aresample=48000[o]')
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',';'.join(fl),'-map','[o]','mix3.wav'],check=True)
