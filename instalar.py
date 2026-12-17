"""Instala o kit no projeto escolhido. Python 3.9+ e biblioteca padrão."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, io, json, re, shutil, stat, sys, tempfile, urllib.request, zipfile
BASE = Path(__file__).resolve().parent
catalog = json.loads((BASE/'catalogo.json').read_text(encoding='utf8'))
def sha(blob):
    return hashlib.sha256(blob).hexdigest()
def digest(files):
    return sha(''.join(k+'\t'+sha(v)+'\n' for k,v in sorted(files.items())).encode())
def read_tree(root):
    return {p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*')
            if p.is_file() and '__pycache__' not in p.parts and not p.is_symlink()}
def unzip(source, prefix=''):
    result={}
    with zipfile.ZipFile(source) as z:
        if sum(o.file_size for o in z.infolist())>420_000_000: raise ValueError('ZIP grande demais')
        for o in z.infolist():
            if o.is_dir() or not o.filename.startswith(prefix):continue
            k=o.filename[len(prefix):]
            if k.startswith('.github/'):continue
            if (not k or '\\' in k or ':' in k or k.startswith('/') or '..' in PurePosixPath(k).parts
                or stat.S_ISLNK(o.external_attr>>16) or k in result):
                raise ValueError('Entrada inválida em ZIP')
            result[k]=z.read(o)
    return result
def files_for(r,cache):
    n=r['id']
    if r['mode']=='projeto':
        files=read_tree(BASE/r['path'])
    elif r['mode'] in ('local','opcional'):
        raw=(BASE/'pacotes'/(n+'.zip')).read_bytes()
        if sha(raw)!=r['zip_sha256']: raise ValueError('Pacote alterado: '+n)
        files=unzip(io.BytesIO(raw))
    else:
        repo,rev=r['repo'],r['commit']
        if repo not in ('remotion-dev/skills','feitangyuan/onetake') or not re.fullmatch('[0-9a-f]{40}',rev):
            raise ValueError('Origem inválida')
        if repo not in cache:
            url='https://codeload.github.com/'+repo+'/zip/'+rev
            with urllib.request.urlopen(url,timeout=120) as resp:raw=resp.read(190_000_001)
            if len(raw)>190_000_000:raise ValueError('Download grande demais')
            cache[repo]=unzip(io.BytesIO(raw),repo.split('/')[1]+'-'+rev+'/')
        sub=r['path']+'/' if r['path'] else ''
        files={k[len(sub):]:v for k,v in cache[repo].items() if k.startswith(sub)}
    if 'sha256' in r and digest(files)!=r['sha256']: raise ValueError('Conteúdo divergente: '+n)
    if not re.search('^name: '+re.escape(r['name'])+r'\s*$',files['SKILL.md'].decode('utf8'),re.M):
        raise ValueError('Nome inválido: '+n)
    return files
def write_new(dest,files,check):
    # Não mesclar nem substituir uma versão local diferente.
    if dest.is_symlink():raise ValueError('Destino simbólico: '+str(dest))
    if dest.exists():
        if not dest.is_dir() or any(not (dest/k).is_file() or (dest/k).read_bytes()!=v for k,v in files.items()):
            raise ValueError('Conflito preservado: '+str(dest))
        return 'verificado'
    if check: raise ValueError('Ausente: '+str(dest))
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        tmp=Path(temp)/'novo'
        for k,v in files.items():
            p=tmp/k
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(v)
        if digest(read_tree(tmp))!=digest(files): raise ValueError('Falha na cópia')
        tmp.rename(dest)
    return 'instalado'
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('destino',type=Path)
    ap.add_argument('--offline',action='store_true',help='Sem downloads, omite as 12 skills Remotion')
    ap.add_argument('--muapi',action='store_true',help='Adiciona os arquivos da integração, sem chamadas de API')
    ap.add_argument('--onetake-licenciado',action='store_true',help='Apenas para uso autorizado pela licença do fornecedor')
    ap.add_argument('--verificar',action='store_true',help='Só confere. Use as mesmas opções de instalação')
    args=ap.parse_args()
    root=args.destino.expanduser().resolve()
    if root==BASE or BASE in root.parents or root==root.parent or root==Path.home():
        ap.error('Use uma pasta própria de trabalho fora do kit')
    if args.offline and args.onetake_licenciado:ap.error('OneTake requer download')
    skills=root/'.agents'/'skills'
    for d in [skills,root/'.agents',root/'estudio',root/'privado']:
        if d.resolve()!=d:ap.error('Destino redirecionado: '+str(d))
    cache={}; errors=[]; count=0
    for r in catalog:
        if ((r['mode']=='origem' and args.offline) or (r['mode']=='opcional' and not args.muapi)
            or (r['mode']=='restrito' and not args.onetake_licenciado)):continue
        try:
            print(r['id'],write_new(skills/r['id'],files_for(r,cache),args.verificar))
            count+=1
        except Exception as e:errors.append(r['id']+' '+str(e))
    books={n:(BASE/n).read_bytes() for n in ['PROMPT.txt','PERGUNTAS.md','FORMATOS.md','PROMPTS.md','CATALOGO.md','catalogo.json','revisar.py']}
    books.update({'modelos/'+k:v for k,v in read_tree(BASE/'modelos').items()})
    print('estudio',write_new(root/'estudio',books,args.verificar))
    guide=root/'AGENTS.md'
    if guide.is_symlink():raise ValueError('AGENTS.md redirecionado')
    if not guide.exists() and not args.verificar:guide.write_bytes((BASE/'PROJETO.md').read_bytes())
    if not guide.exists() or guide.read_bytes()!=(BASE/'PROJETO.md').read_bytes():
        print('Atenção: AGENTS.md preexistente ou ausente. Leia PROJETO.md à parte e concilie as instruções.')
    if not args.verificar:
        for fol in ['01_referencias','02_brutos','03_marca','04_som','05_montagem','06_pilotos','07_masters','08_revisao']:
            (root/'privado'/fol).mkdir(parents=True,exist_ok=True)
        for k,v in read_tree(BASE/'modelos').items():
            p=root/'privado'/k
            if not p.exists() and not p.is_symlink(): p.write_bytes(v)
        ig=root/'privado'/'.gitignore'
        if not ig.exists() and not ig.is_symlink():ig.write_text('*\n')
    for k in read_tree(BASE/'modelos'):
        if not (root/'privado'/k).is_file():errors.append('Modelo ausente: '+k)
    print('Skills conferidas:',count,'de',len(catalog),'no catálogo. Não foram executadas ferramentas de terceiros.')
    for tool in ['ffmpeg','ffprobe','node','git']:print(tool,shutil.which(tool) or 'não encontrado no PATH')
    if errors:
        for err in errors:print(err,file=sys.stderr)
        return 1
    return 0
if __name__=='__main__':sys.exit(main())
