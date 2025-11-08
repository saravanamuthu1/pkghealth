# 🩺 pkghealth — Python Package Health Checker

**pkghealth** is a lightweight command-line tool that checks the health and version status of Python packages listed in a `requirements.txt` file.  
It helps developers quickly identify which packages are **installed**, **outdated**, or **missing**, and compares them against the latest versions published on **PyPI**.

---

## 🚀 Features

✅ Parse any `requirements.txt` file  
✅ Check if packages are installed locally  
✅ Compare installed versions with latest PyPI releases  
✅ Highlight outdated or missing packages  
✅ CLI-friendly — works directly from your terminal  
✅ (Optional) Colorized output for quick readability  

---

## 🛠️ Installation

First, make sure you have **Python 3.8+** and `pip` installed.

### 1. From Local Build (for Development)
If you built the package yourself:
```bash
pip install dist/pkghealth-0.1.0-py3-none-any.whl
