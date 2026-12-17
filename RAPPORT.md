# Rapport de TP – CI/CD M1

Nom(s) :GHAMLOULI 
Dépôt :
Règles de protection choisies et justification :
Restrict deletion: Empêche la suppression accidentelle ou malveillante de main, qui ferait perdre la référence de production. Block force pushes: Interdit de réécrire l'historique de main, ce qui garantit la traçabilité et l'intégrité des commits déjà validés. Require a pull request before merging (1 approbation): Force une revue par un second regard, donc empêche le code jamais relu d'arriver en production. Dismiss stale pull request approvals when new commits are pushed: Évite qu'un auteur fasse approuver un petit changement puis ajoute du code non relu avant la fusion. Require review from Code Owners: Garantit que les fichiers sensibles (notamment .github/workflows/) sont validés par leur propriétaire désigné dans CODEOWNERS. Require conversation resolution before merging: Empêche de fusionner tant qu'une remarque du relecteur reste sans réponse, donc évite d'ignorer un défaut signalé. Liste de contournement vide: Supprime toute exception : même un administrateur doit passer par une Pull Request.
<img width="945" height="558" alt="image" src="https://github.com/user-attachments/assets/b98d0ba9-19cc-48ee-ab1e-9b6e8901e1f9" />



fbeec26b-2bb3-4482-a9cc-aea1ee2f3247
Durée du pipeline avant / après cache :

Sans cache : 31 s

Avec cache, premier passage : 53 s

Avec cache, second passage : 35 s


## Jour 1 – Contrôle des changements et premier pipeline

## Jour 2 – Build, versionnement et déploiement continu

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
