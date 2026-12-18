# usage: python3 music_mix.py music.mp3 out.wav [base.wav] [offset_LU]
# Musik wird auf "Handy-Lautstärke" eingepegelt: gemessen mit Hochpass 300 Hz (Handylautsprecher geben kaum Bass wieder).
import subprocess,sys,re
m,out=sys.argv[1],sys.argv[2]
V=sys.argv[3] if len(sys.argv)>3 else '/tmp/reel_ru/voice_only.wav'
OFF=float(sys.argv[4]) if len(sys.argv)>4 else 6
DUR=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V]))
def lufs(f,pre=''):
    e=subprocess.run(['ffmpeg','-i',f,'-af',pre+'ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
EQ="highpass=f=70,equalizer=f=60:t=q:w=1:g=-4,equalizer=f=2500:t=q:w=1.5:g=4"
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',m,'-af',EQ,'-t',str(DUR),'/tmp/_m.wav'],check=True)
ph='highpass=f=300,'
gm=lufs(V,ph)-OFF-lufs('/tmp/_m.wav',ph)
def run(g,o):
    fc=(f"[1:a]volume={gm:.2f}dB,afade=t=in:d=0.3,afade=t=out:st={DUR-0.8}:d=0.8[m];[0:a]asplit=2[v][sc];"
        "[m][sc]sidechaincompress=threshold=0.05:ratio=2:attack=40:release=500[md];"
        f"[v][md]amix=inputs=2:duration=first:normalize=0,volume={g:.2f}dB,aresample=192000,alimiter=limit=0.8:attack=1:release=60:level=0,aresample=48000[o]")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',V,'-i','/tmp/_m.wav','-filter_complex',fc,'-map','[o]','-ac','2',o],check=True)
g=0
for _ in range(4):
    run(g,out); L=lufs(out)
    if abs(L+14)<0.4: break
    g+=-14-L
print(out,round(L,1))
