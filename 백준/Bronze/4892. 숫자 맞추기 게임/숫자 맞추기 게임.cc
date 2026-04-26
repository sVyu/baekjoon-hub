#include <iostream>
using namespace std;

int main()
{
    int n; cin >> n;
    int c=1;
    
    while(n){
      cout << c++ << ". ";
      if(n%2) cout << "odd ";
      else    cout << "even ";
      cout << n/2 << endl;
      
      cin >> n;
    }
}