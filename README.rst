Vulpy - Web Application Security Lab
====================================

Vulpy is a web application developed in Python / Flask / SQLite that has two faces.

**GOOD**: Tries to code with secure development best practices in mind.

**BAD**: Tries to code like (possibly) you. :p

Is developed has a laboratory for the following courses:

Secure Development of Securetia (https://www.securetia.com/cursos.html)
Secure Development of EducaciónIT (https://www.educacionit.com/curso-de-desarrollo-seguro)

But you can use it has you want (MIT License)


OWASP Application Security Verification Standard
------------------------------------------------

The "GOOD" version (not finished yet) will comply with the OWASP ASVS:

https://www.owasp.org/index.php/Category:OWASP_Application_Security_Verification_Standard_Project

This will permit learn how to develop python code following the best security practices.



Installation
------------

::

   git clone https://github.com/fportantier/vulpy

   cd vulpy

   Vulpy - TP3 : Laboratoire de sécurité Web
   =========================================

   But du dépôt
   -----------

   Vulpy est une application web pédagogique (Python / Flask / SQLite) fournie pour le TP3.
   Elle contient deux versions : une version **"bad"** (avec vulnérabilités) et une version **"good"** (avec meilleures pratiques).

   Objectif du TP
   --------------

   - Comprendre et reproduire des vulnérabilités web courantes (XSS, SQLi, CSRF, etc.).
   - Apprendre à corriger ces problèmes et comparer les deux versions.

   Contenu principal
   -----------------

   - Dossiers `bad/` et `good/` : code des deux versions.
   - `utils/` : outils d'assistance (génération de clés, chiffrement, etc.).
   - `reports/` : rapports d'analyse (bandit, trivy, etc.).

   Installation rapide
   -------------------

   Prérequis : Python 3 et `pip`.

   Commandes minimales :

   .. code-block:: bash

      git clone https://github.com/fportantier/vulpy
      cd vulpy
      pip3 install --user -r requirements.txt

   Initialiser la base de données (exemple pour la version `bad`) :

   .. code-block:: bash

      cd bad
      ./db_init.py

   Lancement de l'application (exemple) :

   .. code-block:: bash

      python3 bad/vulpy.py

   Accès
   -----

   Identifiants par défaut créés lors de l'initialisation :

   ```
   Username  Password
   --------  ---------
   admin     SuperSecret
   elliot    123123123
   tim       12345678
   ```

   Notes supplémentaires
   --------------------

   - Les rapports d'analyse et corrections sont dans `reports/`.
   - Le dépôt est livré sous licence MIT.

   Contact et ressources
   ---------------------

   Pour plus d'informations, consultez les fichiers dans `good/` et `bad/` ou le PDF du TP fourni.

   Licence
   -------

   MIT


