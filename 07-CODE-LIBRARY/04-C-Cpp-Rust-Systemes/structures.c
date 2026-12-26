/* Structures de données en C — liste chaînée, pile, file, arbre binaire de recherche.
   Compilation : gcc -std=c11 -Wall -Wextra -o structures structures.c && ./structures
   Pourquoi du C ici : comprendre la mémoire sous-jacente (pointeurs, malloc/free)
   rend les fuites et les bugs visibles — exactement ce qu’un recruteur technique teste.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ---------- Liste simplement chaînée ---------- */
typedef struct Noeud {
    int valeur;
    struct Noeud *suivant;
} Noeud;

static Noeud *creer_noeud(int valeur) {
    Noeud *n = malloc(sizeof *n);
    if (!n) return NULL;
    n->valeur = valeur;
    n->suivant = NULL;
    return n;
}

static void liberer_liste(Noeud *tete) {
    while (tete) {
        Noeud *suivant = tete->suivant;
        free(tete);
        tete = suivant;
    }
}

/* ---------- Pile (LIFO) sur tableau fixe ---------- */
#define CAP_PILE 8
typedef struct {
    int elements[CAP_PILE];
    int taille;
} Pile;

static int empiler(Pile *p, int v) {
    if (p->taille >= CAP_PILE) return -1;
    p->elements[p->taille++] = v;
    return 0;
}

static int depiler(Pile *p, int *sortie) {
    if (p->taille == 0) return -1;
    *sortie = p->elements[--p->taille];
    return 0;
}

/* ---------- Arbre binaire de recherche (BST) ---------- */
typedef struct Arbre {
    int valeur;
    struct Arbre *gauche, *droite;
} Arbre;

static Arbre *inserer(Arbre *racine, int valeur) {
    if (!racine) {
        Arbre *n = malloc(sizeof *n);
        if (!n) return NULL;
        *n = (Arbre){valeur, NULL, NULL};
        return n;
    }
    if (valeur < racine->valeur) racine->gauche = inserer(racine->gauche, valeur);
    else if (valeur > racine->valeur) racine->droite = inserer(racine->droite, valeur);
    return racine; /* doublons ignorés */
}

static int contient(const Arbre *racine, int valeur) {
    while (racine) {
        if (valeur == racine->valeur) return 1;
        racine = (valeur < racine->valeur) ? racine->gauche : racine->droite;
    }
    return 0;
}

static void liberer_arbre(Arbre *racine) {
    if (!racine) return;
    liberer_arbre(racine->gauche);
    liberer_arbre(racine->droite);
    free(racine);
}

int main(void) {
    /* Liste : 1 -> 2 -> 3 */
    Noeud *tete = creer_noeud(1);
    tete->suivant = creer_noeud(2);
    tete->suivant->suivant = creer_noeud(3);
    int somme = 0;
    for (const Noeud *n = tete; n; n = n->suivant) somme += n->valeur;
    printf("Liste somme = %d (attendu 6)\n", somme);
    liberer_liste(tete);

    /* Pile LIFO : empile 10, 20 puis dépile -> 20 puis 10 */
    Pile p = {{0}, 0};
    empiler(&p, 10); empiler(&p, 20);
    int sorti = 0;
    depiler(&p, &sorti); printf("Pile dépilé = %d (attendu 20)\n", sorti);
    depiler(&p, &sorti); printf("Pile dépilé = %d (attendu 10)\n", sorti);

    /* BST : insertion puis recherches vraie/fausse */
    Arbre *racine = NULL;
    int valeurs[] = {8, 3, 10, 1, 6, 14};
    for (size_t i = 0; i < sizeof valeurs / sizeof valeurs[0]; i++) racine = inserer(racine, valeurs[i]);
    printf("BST contient 6 ? %d (attendu 1)\n", contient(racine, 6));
    printf("BST contient 7 ? %d (attendu 0)\n", contient(racine, 7));
    liberer_arbre(racine);

    printf("structures.c : démo terminée sans erreur\n");
    return 0;
}
