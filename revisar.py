"""Decodificação e relatório técnico do master. Não substitui a revisão editorial."""
import argparse, hashlib, json, shutil, subprocess, sys
from pathlib import Path
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('video',type=Path)
ap.add_argument('--formato',choices=['9:16','16:9','1:1','4:5','16:10','4:3','21:9'])
ap.add_argument('--sem-audio',action='store_true',help='Permite vídeo propositalmente mudo')
ap.add_argument('--max-mb',type=float)
a=ap.parse_args()
p=a.video.resolve(strict=True)
if not all(shutil.which(t) for t in ['ffmpeg','ffprobe']):sys.exit('FFmpeg e FFprobe precisam estar no PATH')
def run(args):
    return subprocess.run(args,capture_output=True,text=True,encoding='utf8',errors='replace')
probe=run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)])
if probe.returncode:sys.exit(probe.stderr or 'Falha na leitura')
s=json.loads(probe.stdout)
v=next((x for x in s['streams'] if x['codec_type']=='video' and not x.get('disposition',{}).get('attached_pic')),None)
au=next((x for x in s['streams'] if x['codec_type']=='audio'),None)
if not v:sys.exit('Sem faixa de vídeo')
flags=[]
w,h=v['width'],v['height']
rot=next((x['rotation'] for x in v.get('side_data_list',[]) if 'rotation' in x),0)
if rot%180:w,h=h,w
if a.formato:
    x,y=map(int,a.formato.split(':'))
    if w*y!=h*x:flags.append('Proporção diferente da solicitada. Confira pixels não quadrados.')
if not au and not a.sem_audio:flags.append('Áudio ausente')
def duration(t):
    try:return float(t.get('duration'))
    except (ValueError,TypeError):return None
if au and duration(v) and duration(au) and abs(duration(v)-duration(au))>0.12:flags.append('Durações de áudio e vídeo diferem mais de 120 ms')
mb=p.stat().st_size/1e6
if a.max_mb and mb>a.max_mb:flags.append('Tamanho acima da meta')
check=run(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(p),'-map','0:v','-map','0:a?','-f','null','-'])
if check.returncode:flags.append('Erro na decodificação')
hashval=hashlib.sha256()
with p.open('rb') as f:
    for block in iter(lambda:f.read(1024*1024),b''):hashval.update(block)
print(json.dumps(dict(arquivo=p.name,sha256=hashval.hexdigest(),MB=round(mb,3),exibicao=[w,h],duracao=duration(s['format']),
    video={k:v.get(k) for k in ['codec_name','avg_frame_rate','pix_fmt','color_space','color_transfer','color_primaries','side_data_list','duration']},
    audio={k:au.get(k) for k in ['codec_name','sample_rate','channels','duration']} if au else None,
    decodificacao=check.returncode==0,erros=check.stderr[-1000:],alertas=flags,
    revisao_editorial='Pendente de escuta e inspeção visual do arquivo exato.'),ensure_ascii=False,indent=2))
sys.exit(1 if flags else 0)
