#include <bits/stdc++.h>
using namespace std;

struct pt{
    int k;
    int x;
    int y;
};

bool cmp(pt a, pt b){
    if(a.x == b.x) return a.y < b.y;
    return a.x < b.x;
}

void solve(){
    int t; cin >> t;
    while(t--){
        int n; cin >> n;
        vector<pt> pts;
        for(int i=1; i<=n; i++){
            int x, y; cin >> x >> y;
            pts.push_back({i, x, y});
        }

        sort(pts.begin(), pts.end(), cmp);
        // for(auto c:pts) cout << c.k << ' ' << c.x << ' ' << c.y << '\n';

        int base = -int(1e9)-1;
        for(auto _pt:pts){
            base = _pt.x;
            cout << _pt.k << ' ' << (base+1) << ' ' << (_pt.y+int(3e8)) << '\n';
        }
    }
}

int main(void){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    solve();
    return 0;
}