// Signed: av_grogu - fault model for eBoot core/boot_log.c, written by a review worker 2027-01-01. Build: gcc -O2 -I<eBoot>/include <this> <eBoot>/core/boot_log.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <setjmp.h>
#include "eos_types.h"
#include "eos_boot_log.h"
#include "eos_hal.h"
#define N 32
#define SZ 512
#define BASE 0x1000u
static uint8_t fl[SZ]; static eos_board_ops_t ops; static jmp_buf pc; static long steps; /* -1 none */
static int mode, stuck=-1, perm_unread=-1, p_read, p_werr, p_eerr; /* per mille */
static long erases, overprog, oob, feeds, last_erase_feed; static uint32_t tick, seq;
static int order[SZ];
static int step(void){ if(steps<0) return 1; if(steps==0) return 0; steps--; return 1; }
static int pm(int p){return p && rand()%1000<p;}
const eos_board_ops_t *eos_hal_get_ops(void){return &ops;}
uint32_t eos_hal_get_tick_ms(void){return ++tick;}
void eos_hal_watchdog_feed(void){feeds++;}
int eos_hal_flash_read(uint32_t a,void*b,size_t l){ if(a<BASE||a+l>BASE+SZ){oob++;return -1;} int s=(a-BASE)/16; if(s==perm_unread||pm(p_read)) return -1; memcpy(b,fl+a-BASE,l); return 0;}
int eos_hal_flash_write(uint32_t a,const void*b,size_t l){ if(a<BASE||a+l>BASE+SZ){oob++;return -1;} uint8_t*d=fl+a-BASE; const uint8_t*s=b;
  for(size_t i=0;i<l;i++) if(d[i]!=0xFF){ if((int)((a-BASE+i)/16)!=stuck) overprog++; break;}
  size_t stop=l; int rc=0; if(pm(p_werr)){stop=rand()%(l+1);rc=-1;}
  for(size_t i=0;i<stop;i++){ if(!step()){ d[i]&=s[i]|(mode==4?rand():0xFF); longjmp(pc,1);} d[i]&=s[i]; } return rc;}
static void stickit(void){ if(stuck>=0) memset(fl+stuck*16,0x5A,16);}
int eos_hal_flash_erase(uint32_t a,size_t l){ if(a!=BASE||l!=SZ){oob++;return -1;} erases++;
  size_t stop=l; int rc=0; if(pm(p_eerr)){stop=(rand()%2)?0:rand()%l; rc=-1;}
  for(size_t i=0;i<stop;i++){ size_t k= mode==0||mode==4?i: mode==1? l-1-i : (size_t)order[i];
    if(!step()){ if(mode==3) for(int j=0;j<SZ;j++) fl[j]|=rand(); /* uniform garbage */
       if(mode==4) for(int j=0;j<64&&k+j<l;j++) fl[k+j]|=rand(); stickit(); longjmp(pc,1);} fl[k]=0xFF; }
  stickit(); return rc;}
typedef struct{int n; uint32_t s[N]; int garb,lastw,hole;} snap;
static void take(snap*o){ memset(o,0,sizeof*o); int er=0; for(int i=0;i<N;i++){ eos_boot_log_entry_t e; memcpy(&e,fl+i*16,16); uint8_t ff[16]; memset(ff,255,16);
   if(!memcmp(&e,ff,16)){er=1;continue;} if(er)o->hole=1; if(e.event==0xC0DE&&e.slot==(e.detail^0xA5A50000u)) o->s[o->n++]=e.detail; else o->garb++; } }
static int sorted(snap*o){ for(int i=1;i<o->n;i++) if(o->s[i]<=o->s[i-1]) return 0; return 1;}
static void app(void){ seq++; eos_boot_log_append(0xC0DE,seq^0xA5A50000u,seq);}
static void dump(const char*t){ printf("%s:",t); for(int i=0;i<N;i++){ eos_boot_log_entry_t e; memcpy(&e,fl+i*16,16); if(e.event==0xC0DE&&e.slot==(e.detail^0xA5A50000u)) printf(" %u",e.detail); else if((e.timestamp&e.event&e.slot&e.detail)==~0u) printf(" ."); else printf(" X"); } printf("\n");}
static void reset(void){ memset(fl,255,SZ); seq=tick=0; steps=-1; stuck=perm_unread=-1; p_read=p_werr=p_eerr=0; erases=0; ops.log_addr=BASE; stickit();}
/* has newest k committed entries of 'want'(ascending list) at end */
static int boot(int a,int b){ if(setjmp(pc)) return 1; eos_boot_log_init(0); for(int i=0;i<a;i++)app(); eos_boot_log_init(0); for(int i=0;i<b;i++)app(); return 0;}
int main(int c,char**v){ (void)c;(void)v; for(int i=0;i<SZ;i++)order[i]=i; srand(1); for(int i=SZ-1;i>0;i--){int j=rand()%(i+1);int t=order[i];order[i]=order[j];order[j]=t;}
 /* A: cuts only. exhaustively single and random multi */
 long runs=0,uns=0,lostnew=0,maxer=0,lostc=0;
 for(mode=0;mode<5;mode++){ long cut; for(cut=0;;cut++){ reset(); steps=cut; int died=0; for(int b=0;b<14&&!died;b++) died=boot(2,3); if(!died)break; steps=-1; runs++;
     snap s,t; take(&s); if(!sorted(&s)&&uns++<3){printf("m%d cut%ld unsorted ",mode,cut);dump("");}
     /* clean boots: newest entries must be preserved (16 minus garbage) */
     for(int b=0;b<30;b++){ take(&s); long e0=erases; uint32_t before=seq; boot(2,3); take(&t); long d=erases-e0; if(b>0&&d>maxer)maxer=d;
        if(!sorted(&t)&&uns++<3){printf("m%d cut%ld b%d unsorted ",mode,cut,b);dump("");}
        /* expected tail: s + 5 new, newest 16-garb */
        uint32_t w[64];int n=0; for(int i=0;i<s.n;i++)w[n++]=s.s[i]; for(uint32_t q=before+1;q<=seq;q++)w[n++]=q; int k=16-s.garb; if(k>n)k=n; 
        int ok=t.n>=k; for(int i=0;ok&&i<k;i++) ok= t.s[t.n-1-i]==w[n-1-i]; if(!ok&&lostnew++<3){printf("LOST m%d cut%ld b%d\n",mode,cut,b);dump(" after");} } } 
   lostc+=cut; }
 printf("A single cut: runs=%ld unsorted=%ld lostnewest=%ld maxerases/cleanboot=%ld overprog=%ld oob=%ld\n",runs,uns,lostnew,maxer,overprog,oob);
 uns=overprog=0; long cleaner=0; for(int r=0;r<300000;r++){ if(r%200==0)reset(); mode=rand()%5; steps=rand()%3?rand()%900:-1; boot(rand()%4,rand()%5); steps=-1; snap s; take(&s); if(!sorted(&s)){ if(uns++<2)dump("multi unsorted");} if(r%200==199){ boot(0,0); long e=erases; boot(0,0); if(erases!=e)cleaner++; } }
 printf("B multi cut 300k boots: unsorted=%ld overprog=%ld oob=%ld erase-again-after-clean=%ld\n",uns,overprog,oob,cleaner);
 /* C stuck slot */
 for(int s=0;s<N;s++){ reset(); mode=0; stuck=s; stickit(); overprog=0; for(int b=0;b<100;b++)boot(2,3); long e=erases; for(int b=0;b<100;b++)boot(2,3); snap t; take(&t); if(s%3==0||s>15){printf("C stuck %2d: erases/100 boots=%ld valid=%d garb=%d sorted=%d newest=%d/%u ",s,erases-e,t.n,t.garb,sorted(&t),t.n?(int)t.s[t.n-1]:-1,seq);dump("");} }
 reset(); long base; for(int b=0;b<100;b++)boot(2,3); base=erases; printf("healthy erases/100 boots=%ld\n",base);
 /* D perm unreadable */
 for(int s=0;s<N;s+=5){ reset(); mode=0; perm_unread=s; for(int b=0;b<100;b++)boot(2,3); printf("D unreadable %d erases=%ld ",s,erases);dump(""); }
 /* E failed erase once after interrupted erase */
 { reset(); mode=0; for(int i=0;i<1;i++){eos_boot_log_init(0);for(int k=0;k<32;k++)app();} steps=10*16; boot(1,0); steps=-1; dump("E after cut"); p_eerr=1000; /* fail */ for(int b=0;b<1;b++){ srand(3); eos_boot_log_init(0); app();app();app();app();app(); } dump("E boot with failed erase"); p_eerr=0; boot(0,0); dump("E next boot, erase works"); app(); dump("E +1"); }
 /* F same with transient unreadable */
 { reset(); eos_boot_log_init(0);for(int k=0;k<32;k++)app(); steps=10*16; boot(1,0); steps=-1; perm_unread=20; boot(2,3); dump("F boot, slot 20 unreadable once"); perm_unread=-1; boot(0,0); dump("F next boot"); }
 /* G random everything incl. transient */
 long tot=0; uns=overprog=oob=0; for(int r=0;r<300000;r++){ if(r%100==0)reset(); mode=rand()%5; p_read=rand()%4?0:20; p_werr=rand()%4?0:100; p_eerr=rand()%4?0:300; steps=rand()%4?-1:rand()%900; boot(rand()%4,rand()%5); snap s;take(&s); tot++; if(!sorted(&s))uns++; }
 printf("G all faults: boots=%ld unsorted=%ld overprog=%ld oob=%ld\n",tot,uns,overprog,oob);
 /* G2: only transient reads / only write errs / only erase errs */
 for(int k=0;k<3;k++){ uns=overprog=0; long er=0; for(int r=0;r<100000;r++){ if(r%100==0){er+=erases;reset();} mode=0; p_read=k==0?10:0;p_werr=k==1?100:0;p_eerr=k==2?300:0; boot(2,3); snap s;take(&s); if(!sorted(&s)){ if(uns++<2){printf("k%d ",k);dump("unsorted");} } } printf("G2 k=%d(0 read,1 write,2 erase) unsorted=%ld overprog=%ld oob=%ld erases=%ld\n",k,uns,overprog,oob,er);} 
 /* H: log_addr 0 */
 reset(); ops.log_addr=0; oob=0; boot(2,3); printf("H log_addr0 erases=%ld\n",erases);
 return 0;}
