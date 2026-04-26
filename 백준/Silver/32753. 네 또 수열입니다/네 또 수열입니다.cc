#include <bits/stdc++.h>
using namespace std;

void solve(){
	int n, k;
	cin >> n >> k;

	if(n==2 && k==1){
		cout << 1 << ' ' << 2;
		return;
	}

	if(n > 1){
		cout << -1;
		return;
	}

	for(auto _:vector<int>(k)) cout << 1 << ' ';
}

int main(void){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	solve();
	return 0;
}