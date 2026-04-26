#include <bits/stdc++.h>
using namespace std;

void solve(){
    int base = 0;
    for(int r=1; r<=2; ++r){
        int a, b; cin >> a >> b;
        int sum = a+b;
        base = (base+(sum-1)%4)%4;
    }
    cout << base+1;
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}