import socket,subprocess,sys,time,os,re
# uzycie: jazda.py plik.d64 krok krok...   krok: k:TEKST klawisze, s:nazwa zrzut, w:sek czekaj, m:polecenie monitora
V='/tmp/vsrc/vice-3.7.1'
port=int(os.environ.get('MP','6510'))
env=dict(os.environ,UCI_PORT='8099',UCI_LOG='/tmp/t/uci%d.log'%port,WIC_LOG='/tmp/t/wic%d.log'%port)
p=subprocess.Popen([V+'/src/x128','-default','-directory',V+'/data','-80col','-VDC64KB',*([] if os.environ.get('BEZULT') else ['-digimax','-digimaxbase','0xdf1c']),'-sounddev','dummy',*(['-userportdevice','11'] if os.environ.get('WIC') else []),'-warp','+autostart-warp','-remotemonitor','-remotemonitoraddress','ip4://127.0.0.1:%d'%port,'-autostart',sys.argv[1]],env=env,stdout=open('/tmp/t/vice%d.log'%port,'w'),stderr=subprocess.STDOUT)
S=None
def czyt():
    out=b''
    try:
        while True:
            d=S.recv(65536); out+=d
            if re.search(rb'\(C:\$[0-9a-f]+\) $',out) or not d: break
    except socket.timeout: pass
    return out
def mon(cmds):
    global S
    if S is None:
        for _ in range(50):
            try: S=socket.create_connection(('127.0.0.1',port),2); break
            except OSError: time.sleep(.2)
        S.settimeout(2)
    out=b''
    for c in cmds: S.sendall(c.encode()+b'\n'); out+=czyt()
    for _ in range(5):                  # monitor czasem wchodzi drugi raz i zatrzymuje emulator
        S.sendall(b'x\n'); S.settimeout(.3)
        try: d=S.recv(65536)
        except socket.timeout: d=b''
        S.settimeout(2)
        if b'(C:$' not in d: break
    return out.decode('latin1')
try:
    time.sleep(float(os.environ.get('START','4')))
    for k in sys.argv[2:]:
        t,v=k.split(':',1)
        if t=='w':
            time.sleep(float(v))
        elif t=='s': print(mon(['screenshot "/tmp/t/%s.png" 2'%v])[-200:] if 0 else mon(['screenshot "/tmp/t/%s.png" 2'%v])[-60:])
        elif t in 'ka':
            if t=='a': v='5593'+''.join('%02x'%(ord(c)-32 if c.islower() else ord(c)) for c in v)+'0d'
            b=[int(x,16) for x in re.findall('..',v)] if re.fullmatch('([0-9a-f]{2})+',v) else v.encode()
            for i in range(0,len(b),8):
                c=b[i:i+8]; mon(['> 034a '+' '.join('%02x'%x for x in c),'> 00d0 %02x'%len(c)])
                for _ in range(40):
                    time.sleep(.3)
                    if re.search(r'00d0  00',mon(['m 00d0 00d0'])): break
                time.sleep(.3)
        elif t=='m': print(mon([v.replace('_',' ')]))
    time.sleep(1)
finally:
    try: S.sendall(b'detach 8\nquit\n'); p.wait(4)
    except Exception: pass
    p.kill()
