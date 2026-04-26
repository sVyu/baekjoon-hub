#include <bits/stdc++.h>
using namespace std;

void solve(){
    int n; cin >> n;
    vector<int> zs(n); for(auto &z:zs) cin >> z;
    int tot = accumulate(zs.begin(), zs.end(), 0);

    int ans[n] = {0,};
    for(int val=1; val<=tot; ++val){
        if((tot % val) != 0) continue;

        int cnt = 0;
        int now = 0;
        for(int z:zs){
            now = (now+z) % val;
            if(now != 0) ++cnt;
        }
        ans[cnt] = val;
    }

    // for(int i=1; i<n; ++i) if(ans[i] == 0) ans[i] = ans[i-1];
    for(int i=1; i<n; ++i) ans[i] = max(ans[i], ans[i-1]);
    for(int a:ans) cout << a << ' ';
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}