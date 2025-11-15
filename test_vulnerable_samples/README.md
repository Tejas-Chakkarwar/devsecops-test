# DevSecOps Test Repository

This repository contains intentionally vulnerable Python code for testing the DevSecOps AI Agent.

## ⚠️ WARNING

**DO NOT use this code in production!** These files contain intentional security vulnerabilities for educational and testing purposes only.

## Vulnerability Summary

This test repository includes **20+ security vulnerabilities** across multiple files:

### vulnerable_app.py
- SQL Injection (HIGH)
- Command Injection (CRITICAL)
- Hard-coded credentials (MEDIUM)
- Insecure random (LOW)
- Insecure deserialization (HIGH)
- Insecure temp file creation (MEDIUM)

### auth.py
- Weak hash algorithm - MD5 (MEDIUM)
- Hardcoded secret keys (HIGH)
- SQL Injection via string formatting (HIGH)
- Weak random for security tokens (MEDIUM)
- Insecure assertion (LOW)
- eval() usage - arbitrary code execution (CRITICAL)

### data_processor.py
- YAML unsafe load (HIGH)
- Pickle deserialization (HIGH)
- No SSL verification (MEDIUM)
- XML external entity vulnerability (HIGH)
- Shell injection via os.system (CRITICAL)

## Expected DevSecOps Agent Actions

When the DevSecOps AI Agent analyzes this repository, it should:

1. ✅ Detect all 20+ vulnerabilities
2. ✅ Prioritize them by severity (CRITICAL > HIGH > MEDIUM > LOW)
3. ✅ Generate AI-powered fix recommendations
4. ✅ Create secure code alternatives
5. ✅ Optionally apply fixes and create a PR

## Testing the Agent

See the main DevSecOps repository for testing instructions.
