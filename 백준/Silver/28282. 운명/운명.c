#include<stdio.h>
#include<stdlib.h>
int main() {

	int a;
	int b;
	int num =0;
	
	scanf("%d %d", &a , &b);
	int* arr1 = (int*)calloc(b,sizeof(int));
	int* arr2 = (int*)calloc(b,sizeof(int));
	
	for (int i = 0; i < a; i++) {
		scanf("%d", &num);
		arr1[num-1] +=1;
	}

	for (int i = a; i < 2*a ; i++) {
		scanf("%d", &num);
		arr2[num-1] += 1;
	}

	int lit = 0;
	long long sum = 0;
	for (int i = 0; i < b; i++) {
		lit = arr1[i];

		for (int j = 0; j < b; j++) {
			if (i == j)
				continue;
			sum = sum + (long long int)arr2[j] * lit;
		}
	}
	printf("%lld", sum);
}