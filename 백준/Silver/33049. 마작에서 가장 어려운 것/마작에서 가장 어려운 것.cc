#include <bits/stdc++.h>
using namespace std;

void solve(){
    int a, b, c; cin >> a >> b >> c;
    for(int k=c; k>=0; --k){
        if(((a+c-k)%3 == 0) and ((b+k)%4 == 0)){
            cout << (a+c-k)/3 << ' ' << (b+k)/4;
            return;
        }
    }

    cout << -1;
    return;
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}