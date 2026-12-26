# Go — squelette typé (à compléter sur une machine avec Go)

> État honnête : Go n’est pas installé sur le poste de génération. Ce fichier est donc un squelette de lecture et un programme d’étude, pas une preuve d’exécution locale. Installe Go (`go version`), puis crée le module et lance les fichiers.

## Pourquoi Go en entretien
Go est très utilisé pour les API, les CLI, le cloud et les microservices : compilation rapide, binaire unique, concurrence simple via goroutines/canaux.

## Programme minimal à taper et exécuter
```go
package main

import "fmt"

type Compte struct {
    Titulaire      string
    SoldeCentimes  int64
}

func (c *Compte) Deposer(montant int64) error {
    if montant <= 0 {
        return fmt.Errorf("montant invalide")
    }
    c.SoldeCentimes += montant
    return nil
}

func main() {
    c := &Compte{Titulaire: "Awa Koné", SoldeCentimes: 100000}
    if err := c.Deposer(5000); err != nil { panic(err) }
    fmt.Println(c.Titulaire, c.SoldeCentimes) // attendu : Awa Koné 105000
}
```

## Commandes (après installation)
```bash
go mod init exemple
go fmt ./...
go vet ./...
go run .
go test ./...
```

## Concepts à retenir
- **Pointeur récepteur** `*Compte` : la méthode modifie l’objet d’origine.
- **Erreurs explicites** : on retourne `error`, on ne lance pas d’exception à la Java.
- **Goroutines/canaux** : concurrence coopérative pour les E/S.

## Exercice
1. Ajoute `Retirer` avec validation équivalente à Java/Python.
2. Ajoute une fonction de transfert qui vérifie avant mutation.
3. Écris un test `go test` pour dépôt invalide et retrait excessif.
