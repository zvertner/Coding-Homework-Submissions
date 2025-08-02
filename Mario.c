#include <stdio.h>



// Get positive integer from user
int main(void)
 {
   int n;
   do
   {
       n = get_int("width: ");
   }
    while (n < 1);
   
// Print out that many question marks 
for (int i = 0; i <n; i ++)
{
    printf("?");
}
print("\n");
  