#include <bits/stdc++.h>
using namespace std;

void solve(){
  int n, m; cin >> n >> m;
  int ans = 0;
  while(n--){
    string s; cin >> s;
    int cnt = 0;
    for(auto &c:s) if(c=='O') ++cnt;
    if(cnt > (m/2)) ans++;
  }
  cout << ans;
}

int main()
{
  ios::sync_with_stdio(0);
  cin.tie(0);
  solve();
  return 0;
}