#include <bits/stdc++.h>    //
using namespace std;

void solve(){
    int n; cin >> n;
    int minx = INT_MAX, maxx = INT_MIN;
    int miny = INT_MAX, maxy = INT_MIN;

    while(n--){
        int x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;    //
        minx = min(minx, x1);
        maxx = max(maxx, x2);

        miny = min(miny, y1);
        maxy = max(maxy, y2);

        cout << 2*(maxx-minx)+2*(maxy-miny) << '\n';    //
    }
}

int main(void){
    ios::sync_with_stdio(0);
    cin.tie(0);
    solve();
    return 0;
}