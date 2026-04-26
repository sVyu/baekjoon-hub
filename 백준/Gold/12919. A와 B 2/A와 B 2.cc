#include <bits/stdc++.h>
using namespace std;

bool pos = false;

int btr(string t, int len_t, string s, int len_s){
    if(len_t == len_s){
        if(t.compare(s) == 0) pos = true;
        return 0;
    }

    if(s[0] == 'B'){
        string new_s = s.substr(1, len_s);
        reverse(new_s.begin(), new_s.end());
        btr(t, len_t, new_s, len_s-1);
    }
    if(s[len_s-1] == 'A'){
        btr(t, len_t, s.substr(0, len_s-1), len_s-1);
    }
    return 0;
}

int solve(){
    string t, s;
    cin >> t >> s;

    btr(t, t.length(), s, s.length());
    cout << pos;

    return 0;
}

int main(void){
    ios::sync_with_stdio(false);
    cin.tie(0);
    solve();
    return 0;
}