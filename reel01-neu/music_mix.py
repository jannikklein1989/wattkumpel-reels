import subprocess,sys,re
m,out=sys.argv[1],sys.argv[2]
V='/tmp/reel3/mix3.wav'
DUR=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V]))
def lufs(f):
    e=subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
gm=-14-lufs(m)-17   # music ~17 LU under voice before ducking
def run(g,o):
    fc=(f"[1:a]atrim=0:{DUR},volume={gm:.2f}dB,afade=t=in:d=0.3,afade=t=out:st={DUR-0.8}:d=0.8[m];[0:a]asplit=2[v][sc];"
        "[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=400[md];"
        f"[v][md]amix=inputs=2:duration=first:normalize=0,volume={g:.2f}dB,aresample=192000,alimiter=limit=0.8:attack=1:release=60:level=0,aresample=48000[o]")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',V,'-i',m,'-filter_complex',fc,'-map','[o]',o],check=True)
run(0,out); g=-14-lufs(out); run(g,out); print(out,round(lufs(out),1))
