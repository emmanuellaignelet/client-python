# Exemple minimal de complétion de chat

`main.py` utilise le [SDK officiel Python](https://github.com/mistralai/client-python) et le modèle `mistral-5-0-flash` pour envoyer une requête de complétion de chat.

## Installation

Python 3.10 ou une version ultérieure est requis. Depuis la racine du projet, installez le SDK avec :

```bash
python -m pip install mistralai
```

## Créer une clé API dans Studio

1. Connectez-vous à [Mistral Studio](https://console.mistral.ai).
2. Ouvrez la page [API Keys](https://console.mistral.ai/api-keys) et sélectionnez **New key**.
3. Donnez un nom à la clé, définissez sa date d’expiration, puis créez-la.
4. Copiez immédiatement la clé : elle ne sera affichée qu’une seule fois.

Définissez ensuite la variable d’environnement dans le terminal que vous utiliserez pour exécuter l’exemple :

```bash
export MISTRAL_API_KEY="votre-cle-api"
```

Avec PowerShell :

```powershell
$env:MISTRAL_API_KEY="votre-cle-api"
```

## Exécuter la requête

Depuis la racine du projet, lancez :

```bash
python examples/mistral/chat/main.py
```

La réponse du modèle s’affiche dans le terminal. Pour plus de détails, consultez la [documentation des complétions de chat](https://docs.mistral.ai/inference/conversations/chat-completion).
