# 🛡️ OmniGuard 360° — Unified Web Quality & Accessibility Sentinel (Zero-LLM)

![Python](https://img.shields.io/badge/Python-100%25-00FF66?style=for-the-badge&logo=python&logoColor=black)
![Playwright](https://img.shields.io/badge/Async_Playwright-Enabled-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Verified-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Zero-LLM](https://img.shields.io/badge/Cost-Zero--LLM_Deterministic-FFD700?style=for-the-badge)

**OmniGuard 360°** is a deterministic, **Zero-LLM** autonomous SDET auditing engine that evaluates any web application across **three critical quality and accessibility pillars in a single Async Playwright execution**—eliminating recurring LLM API costs and latency.

---

## 🎯 The 3-in-1 Audit Pillars

| Pillar | Audit Domain | What OmniGuard 360° Inspects |
| :--- | :--- | :--- |
| **1. Functional & Network Health** | Runtime Stability | Uncaught browser console errors (`console.error`) and failing HTTP `4xx`/`5xx` API requests during page lifecycle. |
| **2. Keyboard-Only Navigation** | Motor Accessibility | Sequential `Tab` key reachability, visible `:focus` indicator rings (`outlineStyle`/`outlineWidth`), and focus trap detection. |
| **3. Screen-Reader & ARIA Semantics** | Assistive Compatibility | Document `<html lang>` declaration, missing `<img>` `alt` attributes, unlabeled form inputs, and non-semantic clickable `<div>`/`<span>` elements. |

---

## 📸 Live Audit & CI/CD Verification Proof

### ❌ Vulnerable Portal Audit (`0/100 FAIL` — 9 Violations Detected)
![OmniGuard 360 Fail Audit](assets/omniguard_fail_audit.png)

### ✅ Compliant Portal Audit (`100/100 PASS` — 0 Violations)
![OmniGuard 360 Pass Audit](assets/omniguard_pass_audit.png)

### 🧪 Automated Pytest Verification (`2/2 Passed` — Zero Warnings)
![Pytest Terminal Verification](assets/pytest_terminal_pass.png)

---

## 🏗️ Project Architecture

```text
omniguard-360/
├── app/
│   ├── __init__.py
│   └── main.py                 # FastAPI Target Server (/broken-portal & /compliant-portal)
├── auditor/
│   ├── __init__.py
│   └── omni_engine.py          # 3-in-1 Async Playwright Core Audit Engine
├── dashboard/
│   └── omni_dashboard.py       # High-Contrast Dark/Green/Gold Streamlit Live UI
├── tests/
│   ├── __init__.py
│   └── test_omniguard.py       # Automated Pytest Verification Suite
├── assets/                     # Audit Screenshots & Standalone Pytest HTML Report
├── pytest.ini
├── requirements.txt
├── .gitignore
└── .gitattributes

```

## ⚡ Quick Start

### 1. Clone & Activate Virtual Environment

```
git clone https://github.com/satyanarayana51115/omniguard-360.git
cd omniguard-360

python -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt
playwright install chromium

```
### 2. Start Target Demo Server (Terminal 1)

```
python -m uvicorn app.main:app --reload

```

### 3. Run Automated Pytest Suite & Generate Report (Terminal 2)

```
pytest -v --html=assets/omniguard_report.html --self-contained-html

```

### 4. Launch Live Command Dashboard

```
streamlit run dashboard/omni_dashboard.py

```