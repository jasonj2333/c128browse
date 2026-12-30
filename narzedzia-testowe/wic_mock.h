/* Atrapa WiC64 wedlug zrodel firmware'u (userport.cpp, service.cpp, tcpClient.cpp).
   Kazdy adres prowadzi do 127.0.0.1:$UCI_PORT. WIC=wersja, np. 2.2.1; WIC_BEZ=1: brak Wi-Fi.
   Pilnuje czasow: 3 ms na odbior ostatniego bajtu, 1 s ciszy przerywa wymiane. */
#include <sys/socket.h>
#include <netinet/in.h>
#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
#include <stdarg.h>
#include "alarm.h"
#include "maincpu.h"
#define MS 985                          /* takty 1 MHz */
enum { SPI, NAGL, TRESC, ROBI, CZEKA, WYS, KONCZY };
static int wst = SPI, wpa2 = 1, wout = 0, wn, wlen, wpos, wsize, wresp, wsock = -1, wdatasent;
static uint8_t wbufr[70000], wo[9000], wpb, wport, wval;
static int wgniazdo_dane; static CLOCK wakt;
static void (*wpo)(void);
static alarm_t *wal = NULL, *wtim = NULL, *wfl = NULL;
static void wlog(const char *f, ...){ const char *n=getenv("WIC_LOG"); if(!n) return; FILE *l=fopen(n,"a"); va_list a; va_start(a,f); fprintf(l,"%8.2fs ",maincpu_clk/985248.0); vfprintf(l,f,a); fputc('\n',l); va_end(a); fclose(l); }
static void wpotw(void){ set_userport_flag(1); set_userport_flag(0); }
static void wza(double ms, void (*f)(void)){ wpo=f; alarm_set(wal, maincpu_clk+(CLOCK)(ms*MS)+2); }
static void wza_cb(CLOCK o, void *d){ void (*f)(void)=wpo; alarm_unset(wal); wpo=NULL; if(f) f(); }
static void wfl_cb(CLOCK o, void *d){ alarm_unset(wfl); wpotw(); }
static void wpotwza(int us){ alarm_set(wfl, maincpu_clk+us); }
static int wstara(void){ const char *v=getenv("WIC"); int a=2,b=2,c=1; if(v) sscanf(v,"%d.%d.%d",&a,&b,&c); return a*10000+b*100+c; }
static void wspi(void){ wst=SPI; wout=0; }
static void wtim_cb(CLOCK o, void *d){
    alarm_unset(wtim);
    if (wst==SPI||wst==ROBI) return;
    if (maincpu_clk-wakt > 1000*MS && wst!=KONCZY){ wlog("PRZERWANE stan %d, poz %d/%d", wst, wpos, wsize); wout=0; wza(5,wspi); wst=KONCZY; return; }
    alarm_set(wtim, maincpu_clk+250*MS);
}
static void wtimstart(void){ wakt=maincpu_clk; alarm_set(wtim, maincpu_clk+250*MS); }
static void wodp1(void){ wst=CZEKA; wtimstart(); wpotw(); if(wlen==0) wza(5,wpotw); }
static void wkoniec(void){ if(wbufr[1]==0x22) wlog("oddano %d B", wsize-3); wza(5,wspi); }
static void wzdejmij(void){ wout=0; wst=KONCZY; wkoniec(); }
static void wblad(int kod, const char *t){ wo[0]=kod; wsize=3+strlen(t); wo[1]=strlen(t); wo[2]=0; memcpy(wo+3,t,strlen(t)); }
static void wrob(void){
    int kom=wbufr[1]; double ms=2; int w=wstara();
    wo[0]=wo[1]=wo[2]=0; wsize=3; wst=ROBI;
    if(getenv("WIC_BEZ") && kom>=0x21 && kom!=0x26){ wblad(3,"WiFi not connected"); }
    else if(kom==0x26){ wo[1]=4; wo[3]=w/10000; wo[4]=w/100%100; wo[5]=w%100; wo[6]=0; wsize=7; }
    else if(kom==0x21){
        struct sockaddr_in a; wbufr[4+wlen]=0; wlog("OPEN '%s'", wbufr+4); ms=60;
        if(wsock>=0) close(wsock); wsock=-1;
        if(strstr((char*)wbufr+4,"dlugo")) ms=8000;
        if(strstr((char*)wbufr+4,"brak")){ ms=3000; wblad(4,"Could not open connection"); }
        else { memset(&a,0,sizeof a); a.sin_family=AF_INET; a.sin_port=htons(atoi(getenv("UCI_PORT"))); a.sin_addr.s_addr=htonl(INADDR_LOOPBACK);
            wsock=socket(AF_INET,SOCK_STREAM,0); if(connect(wsock,(struct sockaddr*)&a,sizeof a)<0) wblad(4,"Could not open connection"); }
    } else if(kom==0x23){ wbufr[4+wlen]=0; wlog("WRITE %d: %s", wlen, wbufr+4);
        if(wsock<0||send(wsock,wbufr+4,wlen,MSG_NOSIGNAL)!=wlen) wblad(4,"TCP connection closed"); }
    else if(kom==0x22){ int r=wsock<0?0:recv(wsock,wo+3,getenv("WIC_ILE")?atoi(getenv("WIC_ILE")):(w>=20102?8192:5744),MSG_DONTWAIT);
        if(r>0){ wo[1]=r; wo[2]=r>>8; wsize=3+r; }
        else if(r==0 && w>=20101) { wblad(4,"TCP connection closed"); wlog("zamkniete"); } }
    else if(kom==0x2e){ wlog("CLOSE"); if(wsock>=0) close(wsock); wsock=-1; }
    else wlog("NIEZNANE %02x", kom);
    wza(ms,wodp1);
}
static void wic_puls(void){
    wakt=maincpu_clk;
    switch(wst){
    case SPI: if(!wpa2) return;
        if(wpb!='R'){ wlog("zly protokol %02x", wpb); return; }
        wbufr[0]=wpb; wn=1; wst=NAGL; wtimstart(); wza(5,wpotw); break;
    case NAGL: wbufr[wn++]=wpb; if(wpo) wlog("BLAD: bajt przed potwierdzeniem");
        if(wn==4){ wlen=wbufr[2]|wbufr[3]<<8; if(wlen) { wst=TRESC; wza(5,wpotw); } else wrob(); } else wpotwza(12); break;
    case TRESC: wbufr[wn++]=wpb; if(wn==4+wlen) wrob(); wpotwza(wn==4+wlen?100:12); break;
    case ROBI: wlog("BLAD albo ponowienie: bajt %02x podczas pracy", wpb); break;
    case CZEKA: if(wpa2){ wlog("nie gotowe: PA2 wysoko"); break; }
        wst=WYS; wout=1; wpos=0; /* fall through */
    case WYS: if(wpos>=wsize) break;
        wval=wo[wpos++];
        if(wpos==wsize){ wst=KONCZY; wpotwza(100); wza(3.1,wzdejmij); }
        else if(wpos==3) wza(8,wpotw);        /* naglowek i tresc to osobne przesylki */
        else wpotwza(12);
        break;
    case KONCZY: break;
    }
}
static void wic_pbx(uint8_t v, int p){ wpb=v; if(p) wic_puls(); }
static uint8_t wic_read(uint8_t o){ return wout?wval:0xff; }
static void wic_pa2(uint8_t v){ wpa2=v&1; }
static int wic_enable(int v){ if(v && !wal){ wal=alarm_new(maincpu_alarm_context,"WICa",wza_cb,NULL); wtim=alarm_new(maincpu_alarm_context,"WICt",wtim_cb,NULL); wfl=alarm_new(maincpu_alarm_context,"WICf",wfl_cb,NULL);} return 0; }
