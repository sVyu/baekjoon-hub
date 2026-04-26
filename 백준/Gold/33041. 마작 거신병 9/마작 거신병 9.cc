#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

void solve(){
    int h; cin >> h;
    vector<int> ws(h);      for(auto &w:ws) cin >> w;
    ll c, d;                cin >> c >> d;
    vector<int> cnts9(h, 0);

    /*
    sub, need
    0 1
    1 1 
    7 1
    8 2
    */
    for(int x=1; x<h; ++x){
        int sub = (9*cnts9[x-1]+1*(ws[x-1]-cnts9[x-1]))-ws[x];
        if(sub >= 0){
            int need = (sub/8)+1;
            int min_cap = min(d, (ll)ws[x]); // 가용공간
            if(need > min_cap){
                cout << -1;
                return;
            }
            cnts9[x] += need;
            d -= need;
        }
    }

    /*
    sub, need
    0 0 -> case 없음
    1 0
    8 0
    9 1
    */
    int max_cap = min(d, (ll)(ws[h-1]-cnts9[h-1]));
    cnts9[h-1] += max_cap;
    d -= max_cap;

    for(int x=h-2; x>=0 and d>0; --x){
        int sub = (9*cnts9[x+1]+1*(ws[x+1]-cnts9[x+1]))-(9*cnts9[x]+1*(ws[x]-cnts9[x]));
        int pos = (sub-1)/8;
        int max_cap = min(pos, ws[x]-cnts9[x]);

        int plus_val = min(d, (ll)max_cap);
        cnts9[x] += plus_val;
        d -= plus_val;
    }

    if(d > 0){
        cout << -1;
        return;
    }

    for(int x=0; x<h; ++x){
        for(int k=0; k<cnts9[x]; ++k) cout << "9 ";
        for(int k=cnts9[x]; k<ws[x]; ++k) cout << "1 ";
        cout << '\n';
    }
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}