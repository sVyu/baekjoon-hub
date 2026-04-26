#include <bits/stdc++.h>
using namespace std;

void solve(){
    int n; cin >> n;

    vector<bool> signs(n+1, 0);
    vector<char> ans_signs(2);

    for(int i=1; i<n; i++){
        cout << "? " << i << " * " << (i+1) << endl;
        char res; cin >> res;
        if(res == '+')  signs[i+1] = signs[i];
        else            signs[i+1] = (signs[i]+1)%2;
    }

    int l = 1, r;
    int base = 0;

    int ti = find(signs.begin()+2, signs.end(), 0)-signs.begin();
    if(ti <= n){
        r = ti;
    }else{
        base = 1;
        l = 2, r = 3;
    }

    cout << "? " << l << " + " << r << endl;
    char res; cin >> res;
    if(res == '+'){
        ans_signs[base] = '+';
        ans_signs[(base+1)%2] = '-';
    } else{
        ans_signs[base] = '-';
        ans_signs[(base+1)%2] = '+';
    }

    cout << "! ";
    for(auto s:vector<int>(signs.begin()+1, signs.end())) cout << ans_signs[s] << ' ';
    cout << flush;
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}