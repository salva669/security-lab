1. WHICH SECRETE DID BANDIT CATCH THAT GITLEAKS MISSED, AND THE OTHER WAY ROUND. WHY?
- Gitleaks captures secrets based on entropy, it checks the measure of disorder, randomness of the words.thus misses on normal paswords but woks well for API KEYS, SECRET_KEYS while the later failes to capture those which in definition arent defined by a word password.

2. A COLLEAGUE PUSHED THE MOH DHIS2 ADMIN PASSWORD TO A PUBLIC REPO AN HOUR AGO AND THEN DELETED IT. WHAT ARE YOUR FIRST THREE ACTIONS IN ORDER?
- Rotate first: means, disable the account or change the admin passwod also revoke any sessions and tokens.
- Second, Check whether it was used: look at the audit trails so as to be able to decide if it was a "near miss" or a data breach
- Lastly, Report and contain: Follow the incident procedure. then clean up, purge the secret  from history (git filter-repo) and fix the root cause with a adding a pre-commit hook

3. WHY IS .env ON A SERVER STILL NOT IDEAL FOR PRODUCTION, AND WHAT REPLACES IT THERE?
- Its a plain file on disk that anyone with shell access can read.
- no access control beyond file permissions
- no audit trail can be established on it
- rotation (change) is manual
- it can be copied around
WHAT REPLACES IT. a secret manager like
- HashiCorp Vault which can be self hosted
- AWS Secrets Manager
- Azure Key Vault, GCP Secret Manager, Kubernetes Secrets
