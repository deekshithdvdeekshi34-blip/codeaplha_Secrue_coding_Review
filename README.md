# CodeAlpha Task 3 - Secure Coding Review

## Overview

This project was completed as part of the CodeAlpha Cyber Security Internship.

The project performs a security review of an intentionally vulnerable Python Flask web application and demonstrates remediation using secure coding practices.

## Objectives

- Review application source code.
- Identify security vulnerabilities.
- Perform static analysis using Bandit.
- Document security findings.
- Apply secure coding practices.
- Test the remediated application.

## Technologies

- Python
- Flask
- SQLite
- Werkzeug
- Bandit
- HTML
- Visual Studio Code

## Vulnerabilities Identified

1. SQL Injection Risk
2. Weak Password Hashing
3. Cross-Site Scripting Risk
4. Information Exposure
5. Debug Mode

## Remediation

The secure version implements:

- Parameterized SQL queries
- Secure password hashing
- Password verification
- Safe Jinja2 template rendering
- Removal of the debug endpoint
- Disabled Flask debug mode

## Static Analysis

Bandit was used to inspect the intentionally vulnerable Python application.

Command:

```bash
bandit -r vulnerable_app.py