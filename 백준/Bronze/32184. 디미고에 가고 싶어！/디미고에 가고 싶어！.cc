#include <iostream>
using namespace std;

int main(void){
    int a, b; cin >> a >> b;
    int ans = 0;

    if(a%2 == 0){
        a++;
        ans++;
    }
    if(b%2){
        b--;
        ans++;
    }

    cout << ans+(b-a+1)/2;
    return 0;
}