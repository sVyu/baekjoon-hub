#include <bits/stdc++.h>
using namespace std;

void solve(){
  int t; cin >> t;
  while(t--){
    int n; cin >> n;
    vector<int> zs(n, 0);
    for(auto &z:zs) cin >> z;

    int cnts_two = 0;
    for(auto z:zs) if(z%2 == 0) ++cnts_two;
    if(cnts_two%2){
      cout << -1 << endl;
      continue;
    }
    
    if(cnts_two==0){
      cout << 1 << endl;
      continue;
    }
    
    int cnt=0;
    for(int i=0; i<n; i++){
      if(zs[i]%2 == 0){
        ++cnt;
        if(cnt == (cnts_two/2)){
          cout << i+1 << endl;
          break;
        }
      }
    }
  }
}

int main()
{
  ios::sync_with_stdio(0);
  cin.tie(0);
  solve();
  return 0;
}