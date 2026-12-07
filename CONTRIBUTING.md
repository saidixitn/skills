# Contributing to Skills

1. Fork or branch from `main` (`git checkout -b feat/new-skill`).
2. Ensure every new skill includes a clear `SKILL.md` with deterministic workflows and no hardcoded secrets.
3. Run the confidentiality scanner and unit tests before pushing:
   ```bash
   python3 scripts/audit_secrets.py
   python3 -m unittest discover -s tests -v
   ```
4. Submit a pull request explaining the skill use case and verification steps.
