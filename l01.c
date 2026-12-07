#include <stdio.h>

int main(void)
{
	int a = 3;
	int b = a + 2;
	a = a * b;
	b = b - 1;
	printf("%d %d\n", a, b);
	return (0);
}
