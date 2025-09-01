#include <stdio.h>

int main () {

int numero;

do{

   printf("Digite o numero par para sair do programa...\n" );
   scanf( "%d",&numero);
    if (numero % 2 == 0)
    {
      printf ("%d é par! \n",numero);
    } else {
      printf ("%d é impar!\n", numero);

    }
    
    } while (numero %2 != 0 );

         printf(" Você Digitou um número par, saindo d programa....\n");
    
    return 0;

   }