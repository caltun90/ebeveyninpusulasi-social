# Ucretsiz gorsel: Pollinations klasik uc (anahtarsiz, IP basina 45 sn'de 1). GitHub Actions'ta calisir.
# Kullanim: python3 gorsel/ucretsiz.py gorsel/istek/<ad>.json  ->  [{"prompt": "...", "out": "x.jpg", "w":768, "h":768, "seed":1}]
import json, sys, time, urllib.parse, urllib.request, os
jobs = json.load(open(sys.argv[1]))
for i, j in enumerate(jobs):
    if os.path.exists(j['out']): continue
    q = urllib.parse.quote(j['prompt'])
    url = f"https://image.pollinations.ai/prompt/{q}?width={j.get('w',768)}&height={j.get('h',768)}&seed={j.get('seed',42)}"
    for deneme in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'ebeveyninpusulasi-gorsel'}), timeout=180)
            data = r.read(); os.makedirs(os.path.dirname(j['out']) or '.', exist_ok=True)
            open(j['out'], 'wb').write(data); print('TAMAM', j['out'], r.headers.get('Content-Type'), len(data)); break
        except Exception as e:
            ra = getattr(e, 'headers', None); ra = int(ra.get('Retry-After', 60)) if ra and ra.get('Retry-After') else 60
            print('HATA', j['out'], e, 'bekle', ra); time.sleep(ra)
    time.sleep(50)
