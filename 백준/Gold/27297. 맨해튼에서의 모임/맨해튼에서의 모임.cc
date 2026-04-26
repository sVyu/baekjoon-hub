#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

void solve(){
    int n, m; cin >> n >> m;
    vector<vector<ll>> dots(m, vector<ll>(n));
    for(auto &r:dots) for(auto &el:r) cin >> el;

    vector<ll> ans(n);
    for(int y=0; y<n; ++y){
        vector<ll> zs(m);
        for(int x=0; x<m; ++x) zs[x] = dots[x][y];
        sort(zs.begin(), zs.end());

        if(m%2) ans[y]=zs[m/2];
        else    ans[y]=(zs[m/2]+zs[(m/2)-1])/2;
    }

    ll tot = 0;
    for(int x=0; x<m; ++x)
        for(int y=0; y<n; ++y) tot += abs(dots[x][y]-ans[y]);
    cout << tot << '\n';
    for(auto k:ans) cout << k << ' ';
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}