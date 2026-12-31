/* Signed: av_grogu - probe of the eos audit trail (services/os) */
#include <eos/os_services.h>
#include <stdio.h>
#include <string.h>
static int lines(const char*p,char*first,int n){FILE*f=fopen(p,"r");int c=0;char b[600];if(!f)return -1;while(fgets(b,sizeof b,f)){if(!c&&first){strncpy(first,b,n-1);first[n-1]=0;}c++;}fclose(f);return c;}
static EosAuditLog l,m,x;
int main(int c,char**v){(void)c;const char*p=v[1];char f[600]="";char msg[32];remove(p);
 eos_audit_init(&l,p);
 for(int i=0;i<300;i++){snprintf(msg,32,"upload v%d",i);eos_audit_record(&l,EOS_AUDIT_UPDATE,"ota",msg);}
 printf("after 300 records: file lines=%d first=%s",lines(p,f,600),f);
 eos_audit_init(&m,p); int r=eos_audit_load(&m);
 printf("restart: load rc=%d entries=%d next_seq=%u\n",r,m.count,m.next_seq);
 eos_audit_record(&m,EOS_AUDIT_UPDATE,"ota","upload after restart");
 printf("after restart+1 record: file lines=%d, new entry seq=%u\n",lines(p,f,600),m.entries[0].sequence);
 r=eos_audit_save(&m); f[0]=0; int n=lines(p,f,600); printf("save rc=%d: file lines=%d first=%s",r,n,f);
 eos_audit_init(&x,"/nonexistent-dir/audit.log");
 printf("unwritable path: record rc=%d load rc=%d\n",eos_audit_record(&x,EOS_AUDIT_UPDATE,"ota","lost"),eos_audit_load(&x));
 return 0;}
