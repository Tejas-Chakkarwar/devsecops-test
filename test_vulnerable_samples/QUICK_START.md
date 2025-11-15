# Quick Start - Test the DevSecOps Agent

## 📋 5-Minute Setup

### 1. Create GitHub Test Repository

```bash
# On GitHub, create new repo: "devsecops-test"
# Then clone it
git clone https://github.com/YOUR_USERNAME/devsecops-test.git
cd devsecops-test
```

### 2. Copy Vulnerable Files

```bash
# Copy these 3 files from DevSecOps/test_vulnerable_samples/ to your test repo:
# - vulnerable_app.py
# - auth.py
# - data_processor.py

# Commit and push
git add *.py
git commit -m "Add vulnerable code for testing"
git push origin main
```

### 3. Configure Agent

Edit `DevSecOps/.env`:
```env
GITHUB_REPO_OWNER=YOUR_USERNAME
GITHUB_REPO_NAME=devsecops-test
```

### 4. Test!

```bash
cd /path/to/DevSecOps

# Get commit hash from test repo
cd /path/to/devsecops-test
git log --oneline -1  # Copy the hash

# Run the agent
cd /path/to/DevSecOps
python main.py --commit <COMMIT_HASH>
```

## 🎯 What You'll See

✅ **~20 vulnerabilities detected**
- 3 CRITICAL (command injection, eval, shell injection)
- 8 HIGH (SQL injection, pickle deserialization, YAML load)
- 6 MEDIUM (hardcoded passwords, weak crypto, no SSL verify)
- 3 LOW (debug mode, weak random, assertions)

✅ **AI-powered fix recommendations**
- Before/after code examples
- Risk explanations
- Prevention guidance

## 🚀 Test Scenarios

### Read-Only Analysis
```bash
python main.py --commit <HASH>
```
Safe, shows vulnerabilities and recommendations

### Apply Fixes Locally
```bash
python main.py --commit <HASH> --auto-fix
```
Modifies code locally, creates backups

### Create Pull Request
```bash
python main.py --commit <HASH> --auto-fix --auto-pr
```
Creates real PR on GitHub with security fixes

## 📊 View Results

**Dashboard:**
```bash
streamlit run demo/dashboard.py
```

**Galileo (LLM Observability):**
[https://console.rungalileo.io](https://console.rungalileo.io)

**Sentry (Error Tracking):**
[https://sentry.io](https://sentry.io)

---

See `TESTING_GUIDE.md` for complete instructions!
