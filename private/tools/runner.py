#!/usr/bin/env python3
"""Deploy Night: portable entry point. Runs actual Docker commands, not mock checks."""
import datetime as dt
import json, os, shutil, socket, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
os.chdir(ROOT)
RUNTIME = ROOT/'runtime'; STATE = ROOT/'.incident-state'; ENV = ROOT/'.env'
MANDATORY = ['env','api','frontend','stack','incident-1','incident-2','incident-3']
NAMES = ['Ghost Host','Too Fast','Port Collision','Bad Gateway','Cache Phantom','Access Denied']

def now(): return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def require(condition, message):
    if not condition: raise RuntimeError(message)
def run(*args, timeout=300, allow=False, quiet=False):
    p = subprocess.run(list(map(str,args)), cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout, encoding='utf-8', errors='replace')
    if p.returncode and not allow: raise RuntimeError(f"Commande en échec : {' '.join(map(str,args))}\n{(p.stdout+p.stderr)[-5000:]}")
    if not quiet:
        if p.stdout.strip(): print(p.stdout.strip(),flush=True)
        if p.stderr.strip(): print(p.stderr.strip(),flush=True)
    return p

def docker(*args, **kw): return run('docker',*args,**kw)
def compose(*args, **kw): return docker('compose',*args,**kw)
def read_json(path, default=None):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else default

def put(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix('.tmp'); temp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8'); temp.replace(path)

def init():
    RUNTIME.mkdir(exist_ok=True); STATE.mkdir(exist_ok=True)
    if not ENV.exists(): shutil.copyfile(ROOT/'.env.example',ENV)
    config=ROOT/'work/config/default.conf'
    require(config.is_file(),'Configuration gateway manquante : work/config/default.conf')

def values():
    # Compose supports more elaborate env syntax; this exercise uses KEY=value only.
    return {k.strip():v.strip() for line in ENV.read_text(encoding='utf-8').splitlines() if line.strip() and not line.lstrip().startswith('#') and '=' in line for k,v in [line.split('=',1)]}
def set_env(key,value):
    lines=ENV.read_text(encoding='utf-8').splitlines(); found=False
    for i,line in enumerate(lines):
        if line.startswith(key+'='): lines[i]=f'{key}={value}'; found=True
    if not found: lines.append(f'{key}={value}')
    ENV.write_text('\n'.join(lines)+'\n',encoding='utf-8')

def progress(): return read_json(RUNTIME/'progress.json',{'started_at':now(),'checks':[]})
def mark(key):
    p=progress()
    if key not in p['checks']: p['checks'].append(key)
    put(RUNTIME/'progress.json',p)
    print(f'[OK] {key} validé.',flush=True)
def active(): return read_json(RUNTIME/'active-incident.json')
def need(*keys): require(all(k in progress()['checks'] for k in keys),'Terminez et validez les étapes précédentes.')
def status_config():
    p=compose('config','--format','json',quiet=True)
    return json.loads(p.stdout)['services']

def wait_for(fn, message, seconds=75):
    until=time.monotonic()+seconds
    while time.monotonic()<until:
        try:
            result=fn()
            if result: return result
        except (RuntimeError, ValueError, subprocess.TimeoutExpired): pass
        time.sleep(2)
    raise RuntimeError(message)

def get(svc,url):
    p=compose('exec','-T',svc,'wget','-qO-',url,quiet=True,allow=True,timeout=10)
    return p.stdout if p.returncode==0 else ''
def status(svc='gateway',url='http://127.0.0.1/api/status'):
    try: return json.loads(get(svc,url))
    except ValueError: return {}
def healthy(require_cache=True):
    s=status()
    if not (s.get('api') and s.get('database') and (s.get('cache') or not require_cache)): return False
    try: games=json.loads(get('gateway','http://127.0.0.1/api/games'))
    except ValueError: return False
    return len(games.get('games',[]))==8 and 'Game Night - Ops Console' in get('gateway','http://127.0.0.1/')
def db_ready():
    return compose('exec','-T','db','pg_isready','-h','127.0.0.1',quiet=True,allow=True,timeout=10).returncode==0

def preflight():
    require(sys.version_info >= (3,9),'Python 3.9 ou supérieur requis')
    require(shutil.which('git'),'Git introuvable. Installez Git avant la garde.')
    # Variables exportées dans le terminal priment sur .env : évitons de fausses injections.
    conflicts=set(values()).intersection(os.environ)
    require(not conflicts,'Retirez du terminal les variables qui masquent .env : '+', '.join(sorted(conflicts)))
    docker('version',quiet=True,timeout=30); compose('version',timeout=30)
    require((ROOT/'work/frontend/nginx.conf').is_file(),'nginx.conf frontend manquant')
    for image in ['node:20-alpine','nginx:1.27-alpine','postgres:16-alpine','redis:7-alpine']:
        if docker('image','inspect',image,allow=True,quiet=True,timeout=20).returncode: docker('pull',image,timeout=300)
    print('[...] Test du registre npm depuis Docker',flush=True)
    def probe(*opts): return docker('run','--rm',*opts,'node:20-alpine','npm','ping','--fetch-timeout=10000','--fetch-retries=0',allow=True,quiet=True,timeout=90).returncode==0
    if probe(): set_env('API_BUILD_NETWORK','default')
    elif sys.platform.startswith('linux') and probe('--network','host'):
        file=ROOT/'work/api/.Dockerfile.preflight'; file.write_text('FROM node:20-alpine\nRUN npm ping --fetch-timeout=10000 --fetch-retries=0\n')
        try: docker('build','--network=host','-f',file,'-t','deploy-night-preflight-build','work/api',timeout=90)
        finally: file.unlink(missing_ok=True)
        set_env('API_BUILD_NETWORK','host')
    else: raise RuntimeError('npm inaccessible depuis Docker. Vérifiez VPN, proxy et DNS.')
    running=compose('ps','-q',quiet=True).stdout.strip()
    if not running:
        ports=[int(values()[k]) for k in ('GATEWAY_PORT','API_HOST_PORT')]
        require(len(set(ports))==2,'Les deux ports hôte doivent être différents avant la garde.')
        for port in ports:
            with socket.socket() as s:
                try: s.bind(('127.0.0.1',port))
                except OSError: raise RuntimeError(f'Port {port} occupé. Adaptez .env ou libérez ce port.')
    mark('env'); print('PREFLIGHT VALIDE')

def image_config(tag): return json.loads(docker('image','inspect',tag,quiet=True).stdout)[0]['Config']
def check_api():
    need('env'); docker('build','--network='+values().get('API_BUILD_NETWORK','default'),'-t','game-night-api','work/api')
    c=image_config('game-night-api'); require('3000/tcp' in (c.get('ExposedPorts') or {}),'Documentez le port API avec EXPOSE.')
    # The service requires PostgreSQL to actually start. Check code/dependencies without starting it.
    docker('run','--rm','--entrypoint','node','game-night-api','-e',"require('express');require('pg');require('redis');require('fs').accessSync('server.js')")
    cmd=' '.join((c.get('Entrypoint') or [])+(c.get('Cmd') or [])); require(('npm' in cmd and 'start' in cmd) or ('node' in cmd and 'server.js' in cmd),'Commande de lancement API manquante.')
    mark('api')

def check_front():
    need('api'); docker('build','-t','game-night-frontend','work/frontend')
    require('80/tcp' in (image_config('game-night-frontend').get('ExposedPorts') or {}),'Le port 80 doit être documenté.')
    docker('run','--rm','--entrypoint','sh','game-night-frontend','-c','nginx -t && grep -q "Game Night - Ops Console" /usr/share/nginx/html/index.html && test -f /etc/nginx/conf.d/default.conf')
    copied=docker('run','--rm','--entrypoint','cat','game-night-frontend','/etc/nginx/conf.d/default.conf',quiet=True).stdout
    require(copied.strip()==(ROOT/'work/frontend/nginx.conf').read_text(encoding='utf-8').strip(),'Copiez explicitement nginx.conf fourni dans l’image.')
    docker('run','--rm','--entrypoint','sh','game-night-frontend','-c','test -s /usr/share/nginx/html/styles.css && test -s /usr/share/nginx/html/app.js && test -s /usr/share/nginx/html/assets/game-1.jpg')
    name=docker('run','-d','game-night-frontend',quiet=True).stdout.strip()
    try:
        for path in ('/','/styles.css','/app.js','/assets/game-1.jpg'):
            wait_for(lambda:docker('exec',name,'wget','-qO','/dev/null','http://127.0.0.1'+path,quiet=True,allow=True,timeout=10).returncode==0,f'Ressource non servie : {path}',20)
    finally: docker('rm','-f',name,quiet=True,allow=True)
    mark('frontend')

def check_stack():
    need('frontend'); require(not active(),'Incident actif : utilisez son check dédié.')
    require(set(status_config())=={'gateway','frontend','api','db','cache'},'La stack doit contenir les cinq services.')
    # Initial DB startup is deliberately staged here. Incident 02 tests full cold start without this aid.
    compose('up','-d','--build','db','cache'); wait_for(db_ready,'PostgreSQL initial non prêt.')
    compose('up','-d','--build'); wait_for(healthy,'Stack indisponible : consultez docker compose ps -a et logs.')
    mark('stack'); print(f"Ouvrez http://localhost:{values().get('GATEWAY_PORT','8080')}")

def inject(n):
    require(1<=n<=6,'Choisissez un incident de 1 à 6.')
    need('stack'); require(not active(),'Un incident est déjà actif. Résolvez-le avant le suivant.')
    if n<=3: need(*MANDATORY[:4+n-1])
    else: need(*MANDATORY,'go-live')
    key=f'incident-{n}' if n<=3 else f'bonus-{n}'
    require(key not in progress()['checks'],'Incident déjà résolu.')
    require(healthy(),'La stack doit être saine avant injection.')
    if n==1: set_env('DB_HOST_OVERRIDE','127.0.0.1')
    elif n==2: set_env('DB_START_DELAY','15')
    elif n==3: set_env('API_HOST_PORT',values()['GATEWAY_PORT'])
    elif n==4:
        p=ROOT/'work/config/default.conf'; content=p.read_text(); require('api:3000' in content,'Configuration gateway nominale attendue.'); p.write_text(content.replace('api:3000','api:3999'),encoding='utf-8')
    elif n==5: set_env('REDIS_HOST_OVERRIDE','127.0.0.1')
    elif n==6: set_env('API_DB_PASSWORD','invalid_release_password')
    data={'incident':n,'title':NAMES[n-1],'started_at':now()}; put(STATE/f'incident-{n:02}.json',data); put(RUNTIME/'active-incident.json',data)
    print(f'ALERTE · Incident {n:02} · {NAMES[n-1]}',flush=True)
    if n==2:
        compose('down'); compose('up','-d',allow=True)
    elif n==4: compose('restart','gateway')
    else:
        result=compose('up','-d','--no-deps','--force-recreate','api',allow=(n==3))
        if n==3: require(result.returncode!=0,'La collision n’a pas été reproduite. Vérifiez le mapping API et gateway dans Compose.')
    print('Injection terminée. Observez les symptômes et les logs avant de modifier la configuration.')

def check_incident(n,key):
    a=active(); require(a and a['incident']==n,'Déclenchez cet incident avant sa validation.')
    if n==2:
        services=status_config(); health=services['db'].get('healthcheck',{}); dep=services['api'].get('depends_on',{}).get('db',{})
        require('pg_isready' in str(health.get('test','')) and not health.get('disable',False),'Ajoutez un healthcheck PostgreSQL fiable.')
        require(dep.get('condition')=='service_healthy','L’API doit attendre PostgreSQL healthy.')
        require(int(values().get('DB_START_DELAY','0'))>=15,'Conservez le délai de simulation (15 s minimum) pour prouver le cold start.')
        compose('down'); compose('up','-d'); wait_for(healthy,'Cold start non robuste. Lisez les logs.',90)
        p=compose('ps','-q','db',quiet=True).stdout.strip(); require(docker('inspect','--format','{{.State.Health.Status}}',p,quiet=True).stdout.strip()=='healthy','PostgreSQL doit être healthy.')
        set_env('DB_START_DELAY','0')
    elif n==4:
        require(status('gateway','http://api:3000/api/status').get('database'),'L’API directe doit répondre.')
        compose('exec','-T','gateway','nginx','-t'); compose('restart','gateway'); wait_for(healthy,'Le chemin gateway -> API reste indisponible.')
    else:
        if n==3:
            ports=status_config()['api'].get('ports',[])
            gw_ports={str(p.get('published')) for p in status_config()['gateway'].get('ports',[])}; require(all(str(p.get('published')) not in gw_ports for p in ports),'Le port API publié ne doit pas entrer en collision avec le gateway.')
        compose('up','-d','--no-deps','--force-recreate','api'); wait_for(healthy,'Service non rétabli. Consultez les logs.')
        if n==5:
            def cached():
                try:return json.loads(get('gateway','http://127.0.0.1/api/games')).get('source')=='redis'
                except ValueError:return False
            wait_for(cached,'Redis ne sert pas les requêtes catalogue.',15)
    data=read_json(STATE/f'incident-{n:02}.json'); data['resolved_at']=now(); put(STATE/f'incident-{n:02}.json',data); (RUNTIME/'active-incident.json').unlink(); mark(key)

def go_live():
    need(*MANDATORY); require(not active(),'Un incident reste actif.'); wait_for(healthy,'La stack finale n’est pas saine.',30)
    services=status_config()
    require(services['api'].get('depends_on',{}).get('db',{}).get('condition')=='service_healthy' and 'pg_isready' in str(services['db'].get('healthcheck',{}).get('test','')), 'Conservez la correction de Too Fast et le healthcheck PostgreSQL.')
    mark('go-live'); print('GAME NIGHT · GO LIVE ! Vérifiez manuellement vos livrables DORA et post-mortem.')

def main():
    require(len(sys.argv)>=2,'Commandes : check, incident, dora'); mode=sys.argv[1]; init()
    if mode=='dora': need(*MANDATORY); run(sys.executable,ROOT/'private/tools/dora-report.py'); return
    require(shutil.which('docker'),'Docker introuvable. Installez et démarrez Docker Desktop ou Docker Engine.')
    require(len(sys.argv)==3,'Indiquez une étape ou un numéro d’incident.'); key=sys.argv[2]
    if mode=='incident': inject(int(key)); return
    require(mode=='check','Commande inconnue.')
    actions={'env':preflight,'api':check_api,'frontend':check_front,'stack':check_stack,'go-live':go_live}
    if key in actions: actions[key]()
    elif key in [f'incident-{i}' for i in range(1,4)]+[f'bonus-{i}' for i in range(4,7)]: check_incident(int(key[-1]),key)
    else: raise RuntimeError('Check inconnu : env, api, frontend, stack, incident-1 à 3, go-live, bonus-4 à 6.')
if __name__=='__main__':
    try: main()
    except (RuntimeError,ValueError,OSError,subprocess.TimeoutExpired) as e: print(f'[KO] {e}',file=sys.stderr); sys.exit(1)
