# Manual Security Review

## 1. SQL Injection

### Vulnerable Code

The vulnerable application constructs SQL queries using string concatenation.

### Risk

An attacker could manipulate user input and potentially change the SQL query.

### Fix

Parameterized SQL queries were implemented using `?` placeholders.

---

## 2. Weak Password Hashing

### Vulnerable Code

The application uses MD5 to hash passwords.

### Risk

MD5 is not suitable for secure password storage.

### Fix

Werkzeug password hashing was implemented using `generate_password_hash()` and `check_password_hash()`.

---

## 3. Cross-Site Scripting Risk

### Vulnerable Code

The search value is directly inserted into an HTML response.

### Risk

Untrusted input could be interpreted as HTML or script.

### Fix

The application uses Flask/Jinja templates with escaped output.

---

## 4. Information Exposure

### Vulnerable Code

The vulnerable application contains a debug endpoint that returns user information.

### Risk

Sensitive user information could be exposed.

### Fix

The debug endpoint was removed from the secure application.

---

## 5. Debug Mode

### Vulnerable Code

Flask debug mode is enabled.

### Risk

Detailed application information may be exposed through error responses.

### Fix

Debug mode was disabled in the secure application.

---

# Conclusion

The manual security review identified five security weaknesses.

The secure version addresses these issues using parameterized SQL queries, secure password hashing, safe template rendering, removal of sensitive debug functionality, and disabled debug mode.