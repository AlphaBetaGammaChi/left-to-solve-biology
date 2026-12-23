#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int score(int *p,int cutoff){
 int a[16][16]={0},s[16]={0},best=0;
 for(int i=0;i<16;i++)for(int j=i+1;j<16;j++){
 int x=(16+p[i])>>(32-__builtin_clz(p[i]^p[j]));
 int y=(16+i)>>(32-__builtin_clz(i^j));
 int sign=p[i]<p[j]?1:-1;
 a[x][y]+=sign;s[y]+=sign;
 }
 for(int k=0;k<16384;k++){
 if(k){int x=15-__builtin_ctz(k);for(int y=1;y<16;y++){a[x][y]=-a[x][y];s[y]+=2*a[x][y];}}
 int z=0;for(int y=1;y<16;y++)z+=abs(s[y]);
 if(z>best)best=z;
 if(120-best<2*cutoff)return -1;
 }
 return (120-best)/2;
}
int main(){srand(19);int record=0;
for(int r=0;r<90;r++){
 int p[16],q[16];for(int i=0;i<16;i++){int j=r?rand()%(i+1):i;p[i]=i;if(i!=j){p[i]=p[j];p[j]=i;}}
 if(!r)for(int i=0;i<16;i++)p[i]=(i%2)*8+(i/2%2)*4+(i/4%2)*2+i/8;
 int best=0;
 for(int k=0;k<180;k++){
 memcpy(q,p,sizeof p);int i=rand()%16,j=k?rand()%16:i,t=q[i];q[i]=q[j];q[j]=t;
 int b=score(q,best);if(b>=best){best=b;memcpy(p,q,sizeof p);}
 if(b>record){record=b;printf("%d",b);for(i=0;i<16;i++)printf(" %d",p[i]);puts("");fflush(stdout);}
 }}}
