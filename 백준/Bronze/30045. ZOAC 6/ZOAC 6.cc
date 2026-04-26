#include <bits/stdc++.h>
using namespace std;

int main()
{
    int n; cin >> n;
    int ans=0;
    while(n--){
      string s; cin >> s;
      int sz = s.size();

      bool check = false;
      for(int i=0; i<(sz-1); ++i){
        if((s[i]=='0' and s[i+1]=='1') or (s[i]=='O' and s[i+1]=='I'))
           check = true;
      }
      
      if(check) ++ans;
    }
    cout << ans;
}