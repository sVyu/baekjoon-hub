#include <bits/stdc++.h>
using namespace std;

void solve(){
    int n, c; cin >> n >> c;

    vector<int> dp(n+1);
    dp[0] = 1;

    for(int i=1; i<=c; ++i){
        int k; cin >> k;
        for(int j=k; j<=n; ++j) dp[j] += dp[j-k];
    }
    cout << dp[n];
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}