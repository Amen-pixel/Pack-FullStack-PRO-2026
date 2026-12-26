#!/usr/bin/env bash
# =====================================================================
# processus_signaux.sh — démonstration commentée des processus et signaux sous Linux
# Lancer : bash processus_signaux.sh
# Ce que tu dois savoir expliquer en entretien :
#   - un processus a un PID ; son parent a un PPID ;
#   - les signaux permettent de demander proprement l'arrêt (TERM), de forcer (KILL = SIGKILL, non rattrapable) ;
#   - le trap intercepte un signal pour nettoyer avant de sortir ;
#   - un job en arrière-plan (&) et wait permettent d'attendre les processus enfants ;
#   - $! contient le PID du dernier processus lancé en arrière-plan ;
#   - $? contient le code de retour de la dernière commande (0 = succès).
# =====================================================================
set -u  # se tromper de variable = arrêt immédiat (protection contre les typos, pas -e : on veut tester les échecs)

compteur_nettoyage=0

nettoyer() {
    compteur_nettoyage=$((compteur_nettoyage + 1))
    echo "[nettoyage $compteur_nettoyage] signal reçu, je ferme proprement les ressources de démo"
}

# trap : dès que le script reçoit TERM/INT, on appelle nettoyer() au lieu de mourir brutalement.
trap nettoyer TERM INT

echo "PID du script courant : $$"
echo "Lancement d'un processus enfant qui compte jusqu'à 20..."
(
    for i in $(seq 1 20); do
        echo "  enfant: $i"
        sleep 0.2
    done
) &
pid_enfant=$!
echo "PID enfant (\$!) = $pid_enfant"

# On laisse tourner un peu, puis on demande l'arrêt propre de l'enfant.
sleep 1
kill -TERM "$pid_enfant" 2>/dev/null || true
wait "$pid_enfant" 2>/dev/null
code_retour=$?
echo "Enfant terminé, code de retour = $code_retour (143 = tué par SIGTERM, c'est normal ici)"

# On déclenche nous-mêmes un nettoyage pour prouver que le trap fonctionne.
nettoyer
echo "processus_signaux.sh : démo OK"
