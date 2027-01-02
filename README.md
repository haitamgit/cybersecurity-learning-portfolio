# Portfolio cybersécurité · Haitam Khoumri

**[Ouvrir le laboratoire CTF — six défis, ressources et indices](https://haitamgit.github.io/cybersecurity-learning-portfolio/02-CTF/)**

[Accueil du portfolio](https://haitamgit.github.io/cybersecurity-learning-portfolio/) · [Études de cas](01-Laboratoires/index.html) · [Validations sur les plateformes](03-Plateformes/index.html)

Ce portfolio rassemble six projets qui couvrent la détection, l’analyse de binaires, l’audit de configurations et la mise à disposition de preuves vérifiables.

## 1. Laboratoire CTF

Le CTF permet de retrouver une information à partir d’une pièce, puis de vérifier le résultat dans CTFd. J’ai préparé les énoncés, les catégories, les indices et les ressources des six exercices. J’ai ensuite configuré le catalogue et vérifié les verdicts de soumission dans le laboratoire local.

| Défi | Travail demandé |
| --- | --- |
| Annuaire de la base Nacre | Croiser les entrées d’un dossier OSINT fictif. |
| Chiffrement de César | Appliquer un décalage sur un exemple pédagogique. |
| Carnet de terrain | Relever une information dans les métadonnées. |
| Connexion inhabituelle | Regrouper les événements d’un journal et repérer une séquence. |
| Suivre le programme | Lire une condition C et prévoir le chemin exécuté. |
| Stockage fictif | Contrôler le paramètre d’accès public d’un stockage simulé. |

![Les six défis affichés dans le catalogue CTFd](ressources/visuels/case-4-3.png)

Le catalogue local présente les six entrées et leur barème. Le [catalogue public](https://haitamgit.github.io/cybersecurity-learning-portfolio/02-CTF/) permet d’ouvrir les énoncés et les pièces de chaque défi. La soumission des réponses s’effectue dans CTFd local.

## 2. Deep Purple · Détection

Pour mesurer l’effet d’un réglage, j’ai rejoué les mêmes cinq scénarios Windows ou Linux avec deux profils. Le profil ajusté abaisse le seuil des échecs répétés et ajoute la prise en compte d’un événement de modification de la journalisation. Les décisions sont conservées dans SQLite pour permettre la relecture.

La couverture du jeu synthétique passe de **3 sur 5 à 5 sur 5**. Deux contrôles négatifs et la relecture après redémarrage ont aussi été vérifiés. [Voir les scénarios, les règles et les captures](01-Laboratoires/Purple-Team/index.html#comparatif).

## 3. Reverse Engineering · C/C++

J’ai compilé douze exécutables ELF64 x86-64, correspondant à quatre cibles dans trois variantes. Sur le programme tariff, Ghidra a permis de repérer une condition au seuil de 10. Les deux essais GDB vérifient son effet sur la valeur de retour.

L’entrée **10 renvoie 20** et l’entrée **11 renvoie 23**. L’atelier relie ces résultats au désassemblage et aux captures des outils. [Voir l’analyse et les essais](01-Laboratoires/Reverse-Engineering/index.html).

## 4. Cloud Security Cosmographer · AWS

J’ai construit un inventaire synthétique de huit ressources, représenté leurs relations, puis exécuté les mêmes dix contrôles sur une configuration initiale et une configuration durcie. Les vues et les exports rattachent chaque constat à la ressource et à la règle concernées.

Le comparatif donne **10 constats avant durcissement et 0 après** pour les contrôles du laboratoire. [Voir la carte et les deux résultats](01-Laboratoires/Cloud-Security/index.html).

## 5. Docker Security Auditor

J’ai comparé trois configurations de référence à partir de leur Dockerfile et de leurs paramètres Compose. Le moteur rattache les écarts à une recommandation, par exemple pour les privilèges, l’utilisateur ou les montages. Le formulaire, les entrées invalides et les exports ont été vérifiés.

Les trois profils obtiennent **100, 84 et 0** selon le barème local. [Voir l’audit et les constats](01-Laboratoires/Docker-Auditor/index.html).

## 6. Portfolio et parcours d’apprentissage

Le site réunit les projets, le CTF et les preuves des plateformes. Les pages, les pièces des exercices et les captures utilisent des liens relatifs pour faciliter la consultation locale. GitHub Pages fournit l’accès public.

| Plateforme | Activités vérifiées |
| --- | --- |
| [Root-Me](03-Plateformes/Root-Me/index.html#validations) | Fichier supprimé, Analyse de logs – attaque web et ELF x86 – 0 protection. **35 points** au total. |
| [Hack The Box Academy](03-Plateformes/Hack-The-Box/index.html#validations) | Intro to Academy, Linux Fundamentals et Windows Fundamentals. Windows Fundamentals est terminé avec **15 sections sur 15**. |
| [TryHackMe](03-Plateformes/TryHackMe/index.html#validations) | Intro to Logs et Introduction to SIEM, chacune à **100 %** et avec **7 tâches validées**. |

## Contribution externe · Planning Poker

Contribution à un projet d’équipe. J’ai mis à jour le workflow d’intégration continue .github/workflows/ci.yml, notamment les permissions de GitHub Actions.

[Dépôt public Planning Poker](https://github.com/melissa-aliouche/Planning_poker) · [Voir le commit de haitamgit](https://github.com/melissa-aliouche/Planning_poker/commit/c889bb4c48074743c59f505fc2bbb365690dd76f)

## Démarche commune

1. Définir la question, les données de référence et le résultat attendu.
2. Exécuter le scénario dans le laboratoire ou sur la plateforme.
3. Vérifier le résultat, documenter son périmètre et conserver une preuve.
4. Mettre à jour la fiche concernée et ce README après vérification.

## Consulter et mettre à jour le dossier

Ouvrir [index.html](index.html) depuis une copie du dépôt pour parcourir les pages locales. Pour servir le site sur son ordinateur, lancer `python app.py` et ouvrir `http://127.0.0.1:8106`. Les tests se lancent avec `python -m unittest -v`.

Le README est écrit en Markdown. Pour ajouter une activité, compléter la section du projet ou de la plateforme avec le résultat et un lien vers sa preuve. Les détails d’exécution figurent dans le [guide](GUIDE.md).
