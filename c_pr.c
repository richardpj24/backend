# include<stdio.h>
# include<stdlib.h>

int main()
{ 
  int a,b;
  printf("Enter the number:");
  scanf("%d",&a);
  printf("Enter the number:");
  scanf("%d",&b);
  printf("sum %d\n",a+b);
  scanf("%d",&a+b);
  if (a+b%2==0)
  printf("Even");
  else
  printf("Odd");
  return 0;
}

