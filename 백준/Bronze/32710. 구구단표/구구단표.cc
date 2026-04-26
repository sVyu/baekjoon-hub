#include <bits/stdc++.h>
using namespace std;

int main(void){
    vector<int> appeared(101, 0);

    for(int i=2; i<10; ++i){
        for(int j=1; j<10; ++j){
            appeared[i] = 1;
            appeared[j] = 1;
            appeared[i*j] = 1;
        }
    }

    int n; cin >> n;
    cout << appeared[n];

    return 0;
}