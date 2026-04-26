#include <bits/stdc++.h>
using namespace std;

void solve(){
  int n; cin >> n;
  vector<int> cnts(2, 0);
  
  while(n--){
    int a, b; cin >> a >> b;
    if(a>b) cnts[0]++;
    else if(a<b) cnts[1]++;
  }
  
  cout << cnts[0] << ' ' << cnts[1];
}

int main()
{
  ios::sync_with_stdio(0);
  cin.tie(0);
  solve();
  return 0;
}