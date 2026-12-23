#include <stdio.h>
int n,M,P[12],Q[12];
int rot(int x,int i){return ((x<<i)|(x>>(n-i)))&M;}
bool bad(int root,int j,int seen,int pos,int neg,int parity){
 for(int i=root;i<n;i++){
 int b=1<<j;if(!((P[i]|Q[i])&b))continue;
 int p=P[i]&~b,q=Q[i]&~b;
 if((pos&q)||(neg&p))continue;
 int odd=parity^!!(Q[i]&b);
 if(i==root){if(odd)return true;}
 else if(!(seen>>i&1)&&bad(root,i,seen|(1<<i),pos|p,neg|q,odd))return true;
 }return false;
}
bool fixed(){
 for(int x=0;x<=M;x++){
 int i=0;for(;i<n;i++)if(((x>>i)&1)!=(((x&P[i])==P[i])&&!(x&Q[i])))break;
 if(i==n)return true;
 }return false;
}
int main(){
for(n=6;n<=11;n++){
 M=(1<<n)-1;
 for(int period=1;period<=2;period++){
 if(n%period)continue;
 long long count=0,safe=0;
 for(int a=0;a<=M;a+=2){
 for(int b=0;b<=(period==1?0:M);b+=2){
 for(int c=b;;c=(c-1)&b){
 for(int i=0;i<n;i++){
 bool alt=i%period;
 P[i]=rot(alt?c:0,i);Q[i]=rot(alt?b^c:a,i);}
 count++;
 if(!bad(0,0,1,0,0,0)&&(period==1||!bad(1,1,2,0,0,0))){
 safe++;
 if(!fixed()){printf("candidate %d %d %d %d %d\n",n,period,a,b,c);return 0;}}
 if(!c)break;
 }}}
 printf("n=%d period=%d tested=%lld no-local-negative=%lld all surviving have fixed points\n",n,period,count,safe);fflush(stdout);
}}}
