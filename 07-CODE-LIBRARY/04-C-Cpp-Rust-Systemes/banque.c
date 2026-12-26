/* Banque en C — struct + fonctions, comme l'original du pack, mais complet et testé.
   Compilation : gcc -std=c11 -Wall -Wextra -o banque banque.c && ./banque
   En C, il n'y a pas de classes : on simule l'encapsulation par des fonctions
   qui prennent un pointeur sur la structure. La validation reste une obligation du code.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char titulaire[64];
    long solde_centimes;
} Compte;

static int deposer(Compte *c, long montant) {
    if (c == NULL || montant <= 0) return -1; /* -1 = erreur, 0 = succès */
    c->solde_centimes += montant;
    return 0;
}

static int retirer(Compte *c, long montant) {
    if (c == NULL || montant <= 0 || montant > c->solde_centimes) return -1;
    c->solde_centimes -= montant;
    return 0;
}

static int transferer(Compte *src, Compte *dst, long montant) {
    /* Transactionnel : on vérifie tout avant de toucher aux soldes. */
    if (src == NULL || dst == NULL || src == dst || montant <= 0) return -1;
    if (montant > src->solde_centimes) return -1;
    src->solde_centimes -= montant;
    dst->solde_centimes += montant;
    return 0;
}

int main(void) {
    Compte awa = {"Awa Koné", 10000000};
    Compte jean = {"Jean Todjo", 5000000};

    if (deposer(&awa, 2500000) != 0) { fprintf(stderr, "dépôt refusé\n"); return 1; }
    /* Intérêts : +2 % sur l'épargne */
    if (deposer(&awa, awa.solde_centimes * 2 / 100) != 0) { fprintf(stderr, "intérêts refusés\n"); return 1; }
    if (retirer(&jean, 1000000) != 0) { fprintf(stderr, "retrait refusé\n"); return 1; }
    if (transferer(&jean, &awa, 500000) != 0) { fprintf(stderr, "transfert refusé\n"); return 1; }

    printf("%s : %ld centimes\n", awa.titulaire, awa.solde_centimes);   /* attendu 13250000 */
    printf("%s : %ld centimes\n", jean.titulaire, jean.solde_centimes); /* attendu 3500000 */

    if (awa.solde_centimes != 13250000L || jean.solde_centimes != 3500000L) {
        fprintf(stderr, "Assertion échouée\n");
        return 1;
    }
    printf("banque.c : assertions OK\n");
    return 0;
}
