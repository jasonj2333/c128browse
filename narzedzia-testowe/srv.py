import http.server,sys,os
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        p=s.path
        r={'/r1':'/c128.html','/r2':'https://example.com/','/r3':'/r3','/r4':'http://inny.pl:8080/k/strona.html'}.get(p)
        if r: s.send_response(302); s.send_header('Location',r); s.end_headers(); return
        if p=='/bin': s.send_response(200); s.send_header('Content-Type','application/zip'); s.end_headers(); s.wfile.write(b'PK'); return
        if p=='/wolno':
            import time
            s.send_response(200); s.send_header('Content-Type','text/html'); s.end_headers()
            for i in range(4): s.wfile.write(b'wiersz %d<br>'%i); s.wfile.flush(); time.sleep(1)
            return
        super().do_GET()
    def log_message(s,*a): open('/tmp/t/srv.log','a').write(s.requestline+' | '+str(s.headers.get('Host'))+'\n')
os.chdir('/tmp/t/www'); http.server.ThreadingHTTPServer(('127.0.0.1',8099),H).serve_forever()
