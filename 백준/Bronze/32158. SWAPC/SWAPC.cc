#include <bits/stdc++.h>
using namespace std;

int main(void){
    int n; cin >> n;
    string s; cin >> s;
    vector<int> pp, pc;

    for(int i=0; i<n; i++){
        char c = s[i];
        if(c == 'P')        pp.push_back(i);
        else if(c == 'C')   pc.push_back(i);
    }

    int sz = min(pp.size(), pc.size());
    for(int i=0; i<sz; i++){
        swap(s[pp[i]], s[pc[i]]);
    }

    for(auto c:s) cout << c;
    return 0;
}