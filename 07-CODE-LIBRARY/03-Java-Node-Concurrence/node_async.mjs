// Node.js asynchrone — Promises, async/await, parallélisme, erreurs.
// Lancer : node node_async.mjs
// Idée centrale d'entretien : JavaScript est mono-thread côté JS, mais les E/S
// (réseau, disque, timers) sont déportées : le moteur les reprend quand elles finissent.
// Conséquence : ne jamais bloquer avec une boucle lourde dans un gestionnaire de requête.

const delai = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function tacheAsynchrone(nom, dureeMs) {
  await delai(dureeMs);
  return `${nom} terminé en ${dureeMs} ms`;
}

async function sequentiel() {
  // await l'un après l'autre = les durées s'ADDITIONNENT.
  const a = await tacheAsynchrone("A", 120);
  const b = await tacheAsynchrone("B", 80);
  return [a, b];
}

async function parallele() {
  // Promise.all lance tout, puis attend le plus lent (pas la somme).
  return Promise.all([tacheAsynchrone("A", 120), tacheAsynchrone("B", 80)]);
}

async function avecErreur() {
  // try/catch attrape les rejets de promesse comme les exceptions synchrones.
  try {
    await delai(30);
    throw new Error("Échec simulé propre");
  } catch (e) {
    return `Erreur capturée proprement : ${e.message}`;
  }
}

async function main() {
  console.log("--- Séquentiel (plus lent, durées additionnées) ---");
  let debut = Date.now();
  console.log(await sequentiel());
  console.log(`Durée séquentielle : ${Date.now() - debut} ms`);

  console.log("--- Parallèle (Promise.all, durée = max) ---");
  debut = Date.now();
  console.log(await parallele());
  console.log(`Durée parallèle : ${Date.now() - debut} ms`);

  console.log("--- Erreur propre ---");
  console.log(await avecErreur());

  // Concurrence partagée : un compteur mis à jour par plusieurs tâches asynchrones.
  // En JS mono-thread, l'incrément lui-même est atomique entre deux await ;
  // mais un motif « lire, attendre, écrire » peut produire des résultats incohérents.
  // C'est exactement le genre de piège qu'on te fera expliquer en entretien.
  let compteur = 0;
  const incrementer = async () => {
    const lu = compteur;
    await delai(5);
    compteur = lu + 1; // si deux tâches lisent la même valeur avant await, un incrément est perdu
  };
  await Promise.all([incrementer(), incrementer(), incrementer()]);
  console.log(`Compteur après 3 incréments concurrents « lire-attendre-écrire » : ${compteur} (leçon : synchroniser les sections critiques)`);
}

main().catch((e) => {
  console.error("Erreur non capturée :", e);
  process.exitCode = 1;
});
