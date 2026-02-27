import re
import os

def generate_unit_tests(files):
    test_content = "# 🧪 Automated Test Plan\n\n"
    
    for file in files:
        with open(file, "r", encoding="utf-8") as f:
            code = f.read()
            # Find function names
            functions = re.findall(r"def\s+(\w+)\(", code)
            
            if functions:
                test_content += f"### Tests for `{os.path.basename(file)}`\n"
                for func in functions:
                    test_content += f"- [ ] `test_{func}`: Verify logic of {func}\n"
                test_content += "\n"

    with open("TEST_SUITE.md", "w", encoding="utf-8") as f:
        f.write(test_content)
    return "✅ TEST_SUITE.md refreshed with new test cases!"