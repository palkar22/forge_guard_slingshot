import re
import os

def scan_security_risks(file_list):
    """Scans code for common security 'no-nos'."""
    findings = []
    
    # 🚩 Patterns to look for
    patterns = {
        "Hardcoded Password": r"(password|passwd|secret|api_key)\s*=\s*['\"].+['\"]",
        "Insecure Eval": r"eval\(",
        "OS Command Injection": r"os\.system\(",
    }

    for file_path in file_list:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            for risk_name, pattern in patterns.items():
                if re.search(pattern, content, re.IGNORECASE):
                    findings.append(f"⚠️ {risk_name} found in {file_path}")

    if not findings:
        return "✅ No common security risks found. AMD Forge-Guard approves!"
    return "\n".join(findings)
