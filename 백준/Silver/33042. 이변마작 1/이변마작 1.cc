#include <bits/stdc++.h>
using namespace std;

void solve(){
    int n; cin >> n;
    map<string, int> m;

    for(int r=1; r<=n; ++r){
        string s; cin >> s; // int -> string
        // cout << m[s];
        if(++m[s] >= 5){
            cout << r;
            return;
        }
    }

    cout << 0;
    return;
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}