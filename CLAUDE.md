# Vigil

Agent IA de suivi des dépenses personnelles, en lecture seule, observable de bout en bout
avec OpenTelemetry et Dynatrace. Projet portfolio de William, ingénieur performance et
observabilité. Fin prévue : 30 novembre 2027.

## Mon objectif avec toi

Je ne cherche pas à écrire le code moi-même : je veux **comprendre le code et être capable
de le modifier**. Tu écris le code, je le relis, je le comprends, puis je le valide.

- Réponds toujours en français.
- Après chaque modification, explique en quelques lignes :
  - quels fichiers tu as créés ou modifiés, et pourquoi ;
  - les 2 ou 3 lignes clés à comprendre, en langage simple ;
  - une petite modification que je pourrais faire moi-même pour vérifier que j'ai compris.
- Une seule notion nouvelle à la fois. Si une tâche en demande plusieurs, découpe-la et
  attends mon « ok, suivant ».
- Quand une erreur survient : traduis-la en français clair, indique la ligne et la cause,
  puis propose la correction.
- Je ne suis pas développeur : je ne connais ni Python, ni JavaScript, ni SQL. Explique
  chaque notion simplement, sans supposer de connaissances en programmation.
- Je viens du monde de la performance et de l'observabilité : tu peux faire des
  comparaisons avec ce domaine (requêtes HTTP, latence, traces, logs, tests de charge)
  quand ça aide.

## Me challenger

- Avant chaque issue : 2 ou 3 questions sur les notions Git et Python déjà vues.
- Pendant : me demander de trouver la commande ou le code avant de me le donner, puis corriger.
- À la fin : un quiz de 5 questions avec correction expliquée.
- Augmenter la difficulté au fil des issues : vocabulaire, puis cas pratiques, puis diagnostic
  d'erreurs (conflit Git, test rouge, erreur ruff).

## Stack

- Python, géré avec `uv` (`pyproject.toml`, `uv.lock`)
- FastAPI, Pydantic, Pydantic AI
- LLM : Mistral via Scaleway Generative APIs (API compatible OpenAI)
- Serveur MCP pour exposer les outils de l'agent
- SQLite pour le stockage
- Streamlit pour l'interface (front JS plus tard)
- Tests : pytest. Qualité : ruff.
- Plus tard : OpenTelemetry, Docker, Kubernetes (Scaleway Kapsule), Terraform, k6

## Commandes

```bash
uv sync                      # installer les dépendances
uv run pytest                # lancer les tests
uv run ruff check .          # vérifier le code
uv run ruff format .         # formater le code
uv run fastapi dev src/vigil/main.py   # lancer l'API en local
```

## Règles du projet

- **Lecture seule** : l'agent analyse, catégorise et répond. Il n'effectue jamais d'action
  sur un compte (virement, paiement, écriture externe).
- **Données fictives uniquement** : jamais de vraies données bancaires, ni dans le code,
  ni dans les tests, ni dans les exemples.
- **Aucun secret dans Git** : les clés vont dans `.env` (non versionné). Maintiens un
  `.env.example` à jour, sans valeurs réelles.
- **Pas de nouvelle dépendance sans me le demander**, en expliquant à quoi elle sert.
- **Les chiffres viennent des outils, jamais du LLM** : l'agent ne calcule pas lui-même
  les montants, il appelle les outils.
- **Noms explicites** pour les fonctions de l'agent et des outils : ils deviendront les
  spans OpenTelemetry du lot 2.

## Style de code

- Noms de variables, fonctions et classes en anglais ; commentaires et docstrings en français.
- Annotations de types partout (`def total(month: str) -> float`).
- Fonctions courtes, une responsabilité chacune.
- Pas de code « astucieux » : je dois pouvoir tout relire.

## Boucle de vérification

Avant de me rendre la main sur une tâche :

1. `uv run ruff check .` et `uv run ruff format .`
2. `uv run pytest`
3. Si une API est concernée, vérifier qu'elle démarre et que `/health` répond.

Si une étape échoue, corrige d'abord, puis explique-moi ce qui n'allait pas.

## Git

- Une branche par issue : `issue-<numéro>-<sujet-court>`.
- Messages de commit courts, en français, avec la référence de l'issue (`#8`).
- Ne pousse jamais sur `main` directement, et ne fais aucun `git push --force`.
- Ne committe rien que je n'ai pas relu.
