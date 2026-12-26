# C# — squelette typé (à compléter sur une machine avec .NET)

> État honnête : .NET n’est pas installé sur le poste de génération. Ceci est un squelette d’étude, pas une preuve d’exécution locale.

## Pourquoi C# en entretien
C# est central dans l’écosystème Microsoft (ASP.NET Core, Unity, applications d’entreprise). Sa syntaxe ressemble à Java, avec des propriétés, LINQ et l’asynchronisme intégré.

## Programme minimal à taper avec le SDK .NET
```csharp
using System;

public class Compte
{
    public string Titulaire { get; }
    public long SoldeCentimes { get; private set; }

    public Compte(string titulaire, long soldeInitial)
    {
        if (soldeInitial < 0) throw new ArgumentOutOfRangeException(nameof(soldeInitial));
        Titulaire = titulaire ?? throw new ArgumentNullException(nameof(titulaire));
        SoldeCentimes = soldeInitial;
    }

    public void Deposer(long montant)
    {
        if (montant <= 0) throw new ArgumentOutOfRangeException(nameof(montant));
        SoldeCentimes += montant;
    }
}

public static class Program
{
    public static void Main()
    {
        var compte = new Compte("Awa Koné", 100_000);
        compte.Deposer(5_000);
        Console.WriteLine($"{compte.Titulaire} : {compte.SoldeCentimes}"); // attendu 105000
    }
}
```

## Commandes (après installation du SDK)
```bash
dotnet new console -o ConsoleApp
# colle le programme dans Program.cs
dotnet run
dotnet test
```

## Concepts à retenir
- **Propriétés** : `get`/`private set` = encapsulation idiomatique.
- **Exceptions typées** (`ArgumentOutOfRangeException`) comme garde-fous.
- **LINQ** : requêtes sur collections intégrées au langage.
- **async/await** : même modèle mental qu’en JavaScript/TypeScript.

## Exercice
1. Ajoute `Retirer` validé.
2. Ajoute un transfert vérifiant avant mutation.
3. Écris un test xUnit pour dépôt invalide.
