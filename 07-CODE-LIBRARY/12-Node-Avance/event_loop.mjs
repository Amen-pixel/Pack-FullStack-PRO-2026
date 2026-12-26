// event_loop.mjs — la boucle d'événements Node.js expliquée par l'ordre d'exécution.
// Lancer : node event_loop.mjs
// Ordre prévisible à réciter en entretien :
//   1) code synchrone immédiat
//   2) microtâches (Promises, queueMicrotask) — prioritaires, vidées entre chaque macrotâche
//   3) timers / E/S (macrotâches)
// C'est pour cela qu'un `await` ne bloque jamais les autres requêtes du même processus.

console.log("1. Synchrone (début du script)");

setTimeout(() => console.log("4. Timer 0 ms (macrotâche)"), 0);

Promise.resolve().then(() => console.log("3. Promise résolue (microtâche)"));

queueMicrotask(() => console.log("3b. queueMicrotask (microtâche enregistrée après la Promise : même file FIFO)"));

console.log("1b. Synchrone (fin du script)");

// Démonstration d'erreur propre : une promesse rejetée doit être attrapée (sinon crash du processus).
async function promesseRejetee() {
  try {
    await Promise.reject(new Error("Échec simulé capturé"));
  } catch (e) {
    console.log("Erreur capturée proprement :", e.message);
  }
}
await promesseRejetee();
