#include <bits/stdc++.h>
using namespace std;

void solve(){
	int n, m; cin >> n >> m;
	string ans = "";
	m-= 1;

	if(m < 26){ // A~Z
		ans = 'A'+m;
	}else{
		string tmp = "";
		m -= 26;

		for(int i=0; i<2; ++i){
			tmp += 'a'+(m % 26);
			m /= 26;	
		}

		reverse(tmp.begin(), tmp.end());
		ans += tmp;
	}

	cout << "SN " << n << ans;
}

int main(void){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	solve();
	return 0;
}