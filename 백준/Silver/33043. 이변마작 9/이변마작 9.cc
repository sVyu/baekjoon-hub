#include <bits/stdc++.h>
using namespace std;

void solve(){
    int n; cin >> n;
    queue<string> q;
    map<string, int> m;

    /*
        edge case
        7 _ _ _ _ 7 7 7 7 7
    */
    int mx = int(1e6);
    int ans = mx;
    while(n--){
        string s; cin >> s;
        q.push(s);
        if(++m[s] >= 5){
            while(!q.empty() and
                (q.front() != s || (q.front() == s and m[q.front()] > 5))){
                --m[q.front()];
                q.pop();
            }
            ans = min(ans, (int)q.size());
        }
    }

    ans = (ans != mx)? ans: -1;
    cout << ans;
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}