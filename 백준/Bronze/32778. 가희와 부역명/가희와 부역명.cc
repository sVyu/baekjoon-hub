#include <bits/stdc++.h>
using namespace std;

void solve(){
    string line;
    getline(cin, line);

    int ti = line.find('(');
    int n = line.length();

    if(ti == -1){
        cout << line << "\n-";
    }else{
        cout << line.substr(0, ti) << '\n' << line.substr(ti+1, n-2-ti);
    }
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}