// https://www.acmicpc.net/board/view/149015
#include<bits/stdc++.h>
using namespace std;

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    stack<int> s;
    string p(2e5+3, ' ');
    int len, i=1,t=0;
    cin >> len;
    int a,r=0;
    while(len--){
        cin >> a;
        t=0;
        while(t == 0){
        
        if( a >= i){
            s.push(i++);
            // cout<<'+'<<"\n";
            p[r] = '+';
            r++;
        }
        else if( !s.empty() && a == s.top()){
            // cout<< '-'<<"\n";
            s.pop();
            p[r] = '-';
            r++;
            t=1;
        }
        else if(s.top() != a){
            cout << "NO";
            return 0;
        }
        }
    }
    for(int l =0; l<r; l++){
        cout << p[l]<<"\n";
    }
    return 0;
}