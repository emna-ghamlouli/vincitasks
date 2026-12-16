# Rapport de TP – CI/CD M1

Nom(s) :GHAMLOULI 
Dépôt :

## Jour 1 – Contrôle des changements et premier pipeline
<<<<<<< ci/premier-pipeline
Règles de protection choisies et justification :
Restrict deletion: Empêche la suppression accidentelle ou malveillante de main, qui ferait perdre la référence de production. Block force pushes: Interdit de réécrire l'historique de main, ce qui garantit la traçabilité et l'intégrité des commits déjà validés. Require a pull request before merging (1 approbation): Force une revue par un second regard, donc empêche le code jamais relu d'arriver en production. Dismiss stale pull request approvals when new commits are pushed: Évite qu'un auteur fasse approuver un petit changement puis ajoute du code non relu avant la fusion. Require review from Code Owners: Garantit que les fichiers sensibles (notamment .github/workflows/) sont validés par leur propriétaire désigné dans CODEOWNERS. Require conversation resolution before merging: Empêche de fusionner tant qu'une remarque du relecteur reste sans réponse, donc évite d'ignorer un défaut signalé. Liste de contournement vide: Supprime toute exception : même un administrateur doit passer par une Pull Request.

Preuve du refus de push direct (capture) : Un git push direct sur main est rejeté par GitHub (GH013: Repository rule violations found for refs/heads/main – « Changes must be made through a pull request »).
![alt text](image.png)


Durée du pipeline avant / après cache :

Difficultés rencontrées :
=======
- Règles de protection choisies et justification :

Restrict deletion: Empêche la suppression accidentelle ou malveillante de main, qui ferait perdre la référence de production.
Block force pushes: Interdit de réécrire l'historique de main, ce qui garantit la traçabilité et l'intégrité des commits déjà validés.
Require a pull request before merging (1 approbation): Force une revue par un second regard, donc empêche le code jamais relu d'arriver en production.
Dismiss stale pull request approvals when new commits are pushed: Évite qu'un auteur fasse approuver un petit changement puis ajoute du code non relu avant la fusion.
Require review from Code Owners: Garantit que les fichiers sensibles (notamment .github/workflows/) sont validés par leur propriétaire désigné dans CODEOWNERS.
Require conversation resolution before merging: Empêche de fusionner tant qu'une remarque du relecteur reste sans réponse, donc évite d'ignorer un défaut signalé.
Liste de contournement vide: Supprime toute exception : même un administrateur doit passer par une Pull Request.


- Preuve du refus de push direct (capture) : Un git push direct sur main est rejeté par GitHub (GH013: Repository rule violations found for refs/heads/main – « Changes must be made through a pull request »).

  <img width="1095" height="647" alt="fbeec26b-2bb3-4482-a9cc-aea1ee2f3247" src="https://github.com/user-attachments/assets/788f01db-1baa-4bff-a924-24ad4ad4eac2" />

- Durée du pipeline avant / après cache : 
- Difficultés rencontrées : 
>>>>>>> main

## Jour 2 – Build, versionnement et déploiement continu

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
