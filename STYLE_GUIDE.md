# Guide de Style & Bonnes Pratiques — Projet Django REST

Ce document définit les règles de qualité logicielle, d'architecture et de revue de code appliquées sur ce dépôt et réutilisées pour le projet **Gestionnaire de Tâches avec JWT**.

## 1. Conventions de Nommage (PEP 8 & Clean Code)
* **Fichiers et modules :** `snake_case` (ex. `permissions.py`, `serializers.py`).
* **Variables, fonctions et champs de modèles :** `snake_case` explicite révélant l'intention sans commentaire (ex. `is_completed`, `cleaned_title`).
* **Classes (Modèles, Serializers, Views, Permissions) :** `PascalCase` sans mots « bruit » comme `Data`, `Info` ou `Object` (ex. `Task`, `TaskSerializer`, `IsTaskOwner`).
* **Constantes globales :** `UPPER_SNAKE_CASE` pour bannir tout nombre magique (ex. `MAX_TASKS_PER_USER = 10`, `MIN_TITLE_LENGTH = 3`).
* **Cohérence des verbes :** Utiliser systématiquement `get_*` pour la lecture, `create_*` pour la création, `update_*` pour la modification et `delete_*` pour la suppression.

## 2. Règles d'Écriture des Fonctions et Classes
* **Responsabilité Unique (SRP) :** Chaque fonction ou méthode doit faire une seule chose et rester courte (< 20 lignes).
* **Encapsulation des conditions :** Extraire les conditions complexes dans des méthodes prédicats préfixées par `is_`, `has_` ou `can_` (ex. `_has_reached_task_limit`).
* **Zéro *Flag Argument* :** Ne jamais passer de booléen pour scinder le comportement d'une fonction en deux ; créer deux fonctions distinctes.
* **Principe DRY (*Don't Repeat Yourself*) :** Factoriser les règles transverses (permissions, validations) dans des classes dédiées.

## 3. Architecture Django REST Framework (DRF)
* **Vues fines (*Thin Views*) :** Les vues (`views.py`) se limitent au routage HTTP et à la déclaration des `permission_classes`.
* **Validation dans les Serializers :** Toutes les règles métier (`validate_<field>`, `validate`) sont isolées dans `serializers.py`.
* **Sécurité par défaut :** Toutes les routes métier exigent `IsAuthenticated` complété par une permission objet (`IsTaskOwner`).

## 4. Hygiène du Code & Contrôle Automatisé
* **Zéro code mort :** Tout bloc de code commenté doit être supprimé avant commit (Git conserve l'historique).
* **Formatage :** Indentation stricte de 4 espaces, longueur maximale de ligne fixée à **88 caractères** (configurée dans `.flake8`).
* **Intégration Continue (CI) :** Tout *push* ou *Pull Request* est automatiquement audité par `flake8 config core` et validé par `python manage.py test` avant déploiement.
