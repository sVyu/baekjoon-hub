#include <bits/stdc++.h>    //
using namespace std;
typedef long long ll;

void solve(){
    int n; cin >> n;

    set<ll> setn;
    setn.insert(0);
    ll nums[n+1]={0};

    for(int i=1; i<=n; i++){
        ll nn = nums[i-1]-i;
        if(nn < 0)          nn = nums[i-1]+i;
        if(setn.count(nn))  nn = nums[i-1]+i;

        nums[i] = nn;
        setn.insert(nn);
    }

    cout << nums[n];
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}