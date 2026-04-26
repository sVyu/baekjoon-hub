#include <bits/stdc++.h>
using namespace std;

void solve(){
    int sab, ma, fab, mb;
    cin >> sab >> ma >> fab >> mb;

    if(sab <= (ma+fab+mb) || sab <= 240){
        cout << "high speed rail";
        return;
    }

    cout << "flight";
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}