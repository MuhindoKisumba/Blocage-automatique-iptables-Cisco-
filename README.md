#  Système de Blocage Automatique d'IP (Python + PostgreSQL + Linux)

##  Description
Ce projet est un script Python qui permet de détecter des **tentatives de connexion suspectes** à partir d'une base de données et de **bloquer automatiquement les adresses IP** via le pare-feu Linux (`iptables`).

Il est conçu pour renforcer la sécurité d’un système en réagissant en temps réel aux activités suspectes.

---

##  Fonctionnalités

-  Analyse des logs de connexion depuis PostgreSQL
-  Détection des activités suspectes (`SUSPICIOUS LOGIN`)
-  Blocage automatique des adresses IP via `iptables`
-  Blocage temporaire (30 minutes par défaut)
-  Déblocage automatique après expiration
-  Liste blanche (IPs autorisées)

---

##  Fonctionnement

### 1. Connexion à la base de données
Le script se connecte à PostgreSQL avec :
```python
DB_CONFIG = {
    "host": "localhost",
    "database": "logistique",
    "user": "postgres",
    "password": "1234"
}
```

---

### 2. Détection des connexions suspectes
Requête exécutée :
```sql
SELECT action
FROM logistique.audit_logs
WHERE action LIKE '%SUSPICIOUS LOGIN%'
ORDER BY id DESC
LIMIT 20;
```

Le script extrait ensuite l'adresse IP depuis le champ `action`.

---

### 3. Blocage des IP
- Utilisation de `iptables` :
  ```bash
  iptables -A INPUT -s <IP> -j DROP
  ```
- L’IP est bloquée pendant **30 minutes (1800 secondes)**

---

### 4. Déblocage automatique
- Vérification régulière des IP bloquées
- Suppression de la règle après expiration :
  ```bash
  iptables -D INPUT -s <IP> -j DROP
  ```

---

### 5. Exécution continue
Le script tourne en boucle :
```python
while True:
    process()
    cleanup()
    time.sleep(30)
```

---

##  Structure du code

- `db()` → Connexion à PostgreSQL
- `process()` → Analyse des logs et blocage IP
- `cleanup()` → Déblocage des IP expirées
- `block_ip_linux()` → Blocage via iptables
- `unblock_ip_linux()` → Déblocage

---

##  Sécurité

### Liste blanche (Whitelist)
Les IP suivantes ne seront jamais bloquées :
```python
WHITELIST = [
    "127.0.0.1",
    "192.168.1.1"
]
```

---

##  Utilisation

1. Installer les dépendances :
   ```bash
   pip install psycopg2
   ```

2. Configurer la base de données dans `DB_CONFIG`

3. Exécuter le script :
   ```bash
   python script.py
   ```

4. S’assurer d’avoir les droits administrateur (sudo) pour `iptables`

---

##  Prérequis

- Python 3.x
- PostgreSQL
- Linux (avec `iptables`)
- Accès root ou sudo

---

##  Limites

-  Dépend fortement du format des logs
-  Utilise `iptables` (non compatible Windows)
-  Pas de persistance des IP bloquées après redémarrage
-  Risque de faux positifs

---

##  Améliorations possibles

-  Sauvegarde des IP bloquées (fichier ou base de données)
-  Support de `ufw` ou `firewalld`
-  Dashboard de monitoring
-  Alertes email ou Telegram
-  Détection avancée (machine learning / scoring)
-  Intégration avec fail2ban

---

##  Licence

Projet libre — à utiliser et améliorer selon tes besoins.
