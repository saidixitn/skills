# Security Policy

## Zero-Leak Standard

Every skill and script in this repository must remain free of API keys, service account JSONs, private IPs, and authenticated connection strings.

Before committing or opening a pull request, run:
```bash
python3 scripts/audit_secrets.py
python3 -m unittest discover -s tests -v
```

## Reporting Issues

If you spot any sensitive pattern or security bug, report it privately via the maintainer profile rather than posting live credentials in a public issue.
