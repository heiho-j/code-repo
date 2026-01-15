#include <stdio.h>
void smile()
{
    printf("Smile!");
}

int main() 
{
    for (int i = 3; i >0 ; i--) 
    {
        for (int j=0; j<i; j++) 
        {
           smile();
        }
        printf("\n");
    }
 
    return 0;
}