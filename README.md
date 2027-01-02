# Cybersecurity Learning Portfolio

Present technical projects, public profiles and learning resources in a static site.

## Portfolio public

[Consulter le portfolio et les rapports](https://haitamgit.github.io/cybersecurity-learning-portfolio/) · [Rapport technique complet](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/rapport.html)

| Projet | Résultat et contribution |
| --- | --- |
| Détection · Deep Purple | [Comparer les cinq scénarios](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/Purple-Team/index.html#comparatif) |
| Analyse C/C++ | [Voir le seuil dans Ghidra et son effet dans GDB](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/Reverse-Engineering/index.html) |
| Audit AWS | [Lire le comparatif de durcissement](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/Cloud-Security/index.html) |
| Audit Docker | [Comparer les trois configurations](https://haitamgit.github.io/cybersecurity-learning-portfolio/01-Laboratoires/Docker-Auditor/index.html) |
| Laboratoire CTF | [Consulter les six exercices](https://haitamgit.github.io/cybersecurity-learning-portfolio/02-CTF/index.html) |

## Run locally

Requires Python 3.12 or later. No Python dependencies are required.
Run **python app.py** from this repository and open <http://127.0.0.1:8106>.
Stop the foreground server with Ctrl+C. Run **python -m unittest -v** to test.

## Architecture

~~~mermaid
flowchart LR
    Browser -->|localhost HTTP| App[Python application]
    App --> View[HTML or export]
    App --> Core[Rules, fixtures or static content]
~~~

Built with Codex assistance. See [the user and developer guide](GUIDE.md) and [LICENSE](LICENSE).

## Local demonstration

![Local application screenshot](docs/interface.png)
