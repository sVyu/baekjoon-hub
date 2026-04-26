#include <stdio.h>
#include <string.h>
int main() {
  char W[1000000];
  int A[26]={0};
  int sl = 0;
  int i = 1;
  int j =0;
  
  scanf("%s",W); // ass
  sl = strlen(W); // sl = 3

 
  
	while(i<=sl) // 3회 반복
    {
     if((int)W[i-1] == (65+j) || (int)W[i-1] == (97+j))
      { 
        A[j] = A[j]+1;  
        i++;
		// printf("[1] j : %d\n", j);
        j = 0;
        continue;
      }
      
      j++; 
    }

  
 // printf("");
  
  
  // int max,temp = 0,0;
  int max = 0, temp = 0;
  int z =0;
  while(z<26)
    {
      if (A[z] > max) 
        {
          max = A[z];
          temp = z;
          z++;
          continue;
          }
      z++;
      
      
    }
	
	for (int y = 0; y < 26 ; y++) {
        if (A[y] == max){
          if(temp == y)
            continue;
          else if(A[y] == max)
          {
            if(temp != y)
            {
            printf("?");
            return 0;
            }
              }
        }
        
    }
  
  printf("%c",(char)(temp+65));
  
  return 0;
}