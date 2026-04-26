#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
typedef long long ll;
using namespace std;

int solve(){
    int n, m;
    cin >> n >> m;

    vector<vector<ll>> mems;
    vector<ll> jw(3, 0);
    // for(int j=0; j<3; j++) cin >> jw[j];
    for(auto &j:jw) cin >> j;
    ll jw_sum = accumulate(jw.begin(), jw.end(), 0LL);;

    for(int i=0; i<n; i++){
        ll sum = 0;
        for(int i=0; i<3; i++){
            ll tmp; cin >> tmp;
            sum += tmp;
        }
        if(sum > jw_sum) continue;

        mems.push_back({sum, i+1});
    }
    sort(mems.begin(), mems.end(), greater<vector<ll>>());

    cout << 0 << ' ';
    int sz = mems.size();
    sz = min(m-1, sz);
    for(int i=0; i<sz; i++){
        cout << mems[i][1] << ' ';
    }

    return 0;
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}