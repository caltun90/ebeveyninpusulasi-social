# Paralel render (4 parça, plan sınırlarında bölünür): for i in 0 1 2 3; do python3 cizgi/parcali.py $i <hikaye> & done; wait
# Çıktı /tmp/seg/<i>.mp4 (önce mkdir -p /tmp/seg); concat ile birleştir, audio/mix.wav ile -c:v copy. Depo kökünden çalıştır.
import sys,math; sys.path.insert(0,'cizgi')
import motor
i=int(sys.argv[1]); v=motor.Video(sys.argv[2])
N=int(v.dur*30); b=[math.ceil(p.t0*30-1e-6) for p in v.story['planlar']] if hasattr(v,'story') else []
cut=[0]+[min(b,key=lambda x:abs(x-N*k/4)) for k in (1,2,3)]+[N]
a,e=cut[i],cut[i+1]
import subprocess
pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'/tmp/seg/{i}.mp4'],stdin=subprocess.PIPE)
for f in range(a,e): pr.stdin.write(v.frame(f/30).tobytes())
pr.stdin.close(); pr.wait(); print(i,a,e,'bitti',pr.returncode)
