#include <bits/stdc++.h>
using namespace std;

void solve(){
    int q; cin >> q;
    while(q--){
        int a, b; cin >> a >> b;
        int gap = (b-a);
        if(a > b) gap = (b+43)-a;

        if(gap <= 21)   cout << "Inner circle line\n";
        else            cout << "Outer circle line\n";
    }
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}