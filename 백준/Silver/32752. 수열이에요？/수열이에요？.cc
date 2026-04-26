#include <bits/stdc++.h>
using namespace std;

void solve(){
	int n, l, r; cin >> n >> l >> r;

	vector<int> zs(n); for(auto &z:zs) cin >> z;
	sort(zs.begin()+l-1, zs.begin()+r);

	vector<int> full_sorted_zs = zs;
	sort(full_sorted_zs.begin(), full_sorted_zs.end());

	for(int i=0; i<n; ++i){
		if(zs[i] != full_sorted_zs[i]){
			cout << 0;
			return;
		}
	}
	cout << 1;
}

int main(void){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	solve();
	return 0;
}