#include <bits/stdc++.h>
using namespace std;

void solve(){
    int t; cin >> t;
    while(t--){
        int n; cin >> n;
        vector<int> zs(2, 0);

        while(n--){
            int k; cin >> k;
            ++zs[k%2];
        }

        if(zs[0] != zs[1]){
            int mx = max(zs[0], zs[1]);
            if(mx%2 == 0){
                cout << "heeda0528" << '\n';
                continue;
            }
            cout << "amsminn" << '\n';
        }
        else cout << "heeda0528" << '\n';
    }
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}