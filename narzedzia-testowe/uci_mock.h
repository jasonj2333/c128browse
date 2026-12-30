/* Atrapa Command Interface: siec przez zwykle gniazda, kazdy adres -> 127.0.0.1:$UCI_PORT */
#include <sys/socket.h>
#include <netinet/in.h>
#include <unistd.h>
#include <errno.h>
#include <fcntl.h>
static uint8_t uc[2048], ud[2048], us[256];
static int ucn, udn, udp, usn, usp, ust, ubusy, uerr;
static int unext;
static void ustat(const char *s){ usn=strlen(s); memcpy(us,s,usn); usp=0; }
static void uci_run(void){
    udn=udp=0; ustat("00,OK");
    FILE *lg = getenv("UCI_LOG")?fopen(getenv("UCI_LOG"),"a"):NULL;
    if (uc[0]!=3) { ustat("21,UNKNOWN COMMAND"); }
    else if (uc[1]==7) {
        struct sockaddr_in a; int s=socket(AF_INET,SOCK_STREAM,0);
        memset(&a,0,sizeof a); a.sin_family=AF_INET; a.sin_port=htons(atoi(getenv("UCI_PORT")?getenv("UCI_PORT"):"8099"));
        a.sin_addr.s_addr=htonl(INADDR_LOOPBACK); uc[ucn]=0;
        if(lg) fprintf(lg,"OPEN %s:%d\n",uc+4,uc[2]|uc[3]<<8);
        if (strstr((char*)uc+4,"brak")) ustat("84,UNRESOLVED HOST");
        else if (connect(s,(struct sockaddr*)&a,sizeof a)<0) { close(s); ustat("85,ERROR OPENING SOCKET"); }
        else { ud[0]=s; udn=1; }
    } else if (uc[1]==9) { if(lg) fprintf(lg,"CLOSE %d\n",uc[2]); if (uc[2]>2) close(uc[2]); }
    else if (uc[1]==0x11) { int r=send(uc[2],uc+3,ucn-3,MSG_NOSIGNAL); if(lg){fprintf(lg,"SEND %.*s\n",ucn-3,uc+3);} ud[0]=r; ud[1]=r>>8; udn=2; }
    else if (uc[1]==0x10) { int l=uc[3]|uc[4]<<8; int r;
        if (l>894) l=894;
        r=recv(uc[2],ud+2,l,MSG_DONTWAIT);
        ud[0]=r; ud[1]=r>>8; udn=2;
        if (r==0) ustat("01,CONNECTION CLOSED BY HOST"); else if (r<0) ustat("02,NO DATA"); else udn=2+r; }
    if(lg) fclose(lg);
    ust=2; ubusy=20; ucn=0;
}
static uint8_t uci_read(uint16_t a){
    switch(a&3){
    case 0: if(ubusy){ubusy--; return 0x11;} return (udp<udn?0x80:0)|(usp<usn?0x40:0)|(ust<<4)|(uerr?8:0);
    case 1: return 0xc9;
    case 2: return udp<udn?ud[udp++]:0;
    default: return usp<usn?us[usp++]:0; }
}
static uint8_t uci_peek(uint16_t a){ return 0; }
static void uci_store(uint16_t a, uint8_t v){
    if((a&3)==0){ if(v&8) uerr=0; if(v&4){ust=0;ucn=0;udn=udp=usn=usp=0;} if(v&2){ust=0;udn=udp=usn=usp=0;}
        if(v&1){ if(ust) uerr=1; else uci_run(); } }
    else if((a&3)==1 && ucn<2000) uc[ucn++]=v;
}
