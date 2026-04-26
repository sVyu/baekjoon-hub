#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct
{
	int ptr;
	char* str;
}World;
//1.스택에 [,(을 집어 넣는다.(Push)
void Push(World* wo, char a)
{
	wo->str[wo->ptr++] = a;
}
//2.[,(을 빼낸다.(Pop)
int Pop(World* wo, char a)
{
	if (a == ']')a = '[';
	else a = '(';
	if (--wo->ptr < 0)return -1;
	if (wo->str[wo->ptr] == a) {
		wo->str[wo->ptr] = '\0';
		return 0;
	}
	else
		return -1;
}
int main()
{
	int len;
	World Balance;
	char string[200] = { 0, };

	while (1)
	{
		gets(string);
		//fgets(string, sizeof(string), stdin);

		if (strcmp(string, ".") == 0)break;
		len = strlen(string);

		Balance.ptr = 0;
		Balance.str = (char*)calloc(len, sizeof(char));
		for (int i = 0; i <= len; i++)
		{
			if (string[i] == '(' || string[i] == '[')
			{
				Push(&Balance, string[i]);
			}
			else if (string[i] == ')' || string[i] == ']')
			{
				if (Pop(&Balance, string[i]) == -1)
				{
					*Balance.str = 'd';
					break;
				}
			}
			//printf("%s\n", Balance.str);
		}
		if (*Balance.str == NULL)
		{
			printf("yes\n");
		}
		else
			printf("no\n");
		free(Balance.str);
	}
	return 0;
}