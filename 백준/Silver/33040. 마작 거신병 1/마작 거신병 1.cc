#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

void solve(){
    int h, w; cin >> h >> w;
    ll c, d; cin >> c >> d;

    vector<int> cnts9(h, 0);

    for(int i=0; i<h; ++i){
        cnts9[i] = i;
        d -= i;
        if(d < 0){
            cout << -1;
            return;
        }
    }

    ll base_gap = w-cnts9[h-1];
    for(int i=h-1; i>=0; --i){
        ll gap = min(d, base_gap);
        cnts9[i] += gap;
        d -= gap;
        if(d <= 0){
            break;
        }
    }

    if(d > 0){
        cout << -1;
        return;
    }

    for(int x=0; x<h; ++x){
        for(int k=0; k<cnts9[x]; ++k) cout << "9 ";
        for(int k=cnts9[x]; k<w; ++k) cout << "1 ";
        cout << '\n';
    }
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}