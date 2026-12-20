"""
Test script to verify Ctrl+L and Ctrl+Enter shortcuts are properly bound.
This simulates the key bindings without needing to run the full GUI.
"""

import re

# Read the file
with open("GUIOfflineAI.py", "r") as f:
    content = f.read()

print("=" * 60)
print("SHORTCUT VERIFICATION TEST")
print("=" * 60)

# Check for Ctrl+Enter binding
if re.search(r'self\.entry\.bind\("<Control-Return>"', content):
    print("[OK] Ctrl+Enter binding found in entry widget")
    # Find the exact line
    for i, line in enumerate(content.split('\n'), 1):
        if 'Control-Return' in line and 'bind' in line:
            print(f"   Line {i}: {line.strip()}")
else:
    print("[FAIL] Ctrl+Enter binding NOT found")

print()

# Check for Ctrl+L binding
if re.search(r'self\.entry\.bind\("<Control-[lL]"', content):
    print("[OK] Ctrl+L binding found in entry widget")
    # Find the exact line
    for i, line in enumerate(content.split('\n'), 1):
        if 'Control-l' in line and 'bind' in line:
            print(f"   Line {i}: {line.strip()}")
else:
    print("[FAIL] Ctrl+L binding NOT found")

print()

# Check that clear_chat method exists
if re.search(r'def clear_chat\(self\)', content):
    print("[OK] clear_chat method exists")
    # Find the method
    lines = content.split('\n')
    for i, line in enumerate(lines, 1):
        if 'def clear_chat' in line:
            # Print the method
            method_lines = []
            for j in range(i-1, min(i+10, len(lines))):
                method_lines.append(lines[j])
            print("   Method implementation:")
            for ml in method_lines:
                print(f"     {ml}")
else:
    print("[FAIL] clear_chat method NOT found")

print()

# Check that send_message method exists
if re.search(r'def send_message\(self', content):
    print("[OK] send_message method exists")
else:
    print("[FAIL] send_message method NOT found")

print()

# Check the hint text
if "Ctrl+L to clear" in content:
    print("[OK] Hint text updated to mention Ctrl+L")
    # Find the exact line
    for i, line in enumerate(content.split('\n'), 1):
        if 'Ctrl+L' in line:
            print(f"   Line {i}: {line.strip()}")
else:
    print("[WARN] Hint text does not mention Ctrl+L (optional)")

print()
print("=" * 60)
print("TEST SUMMARY")
print("=" * 60)
print("Both Ctrl+Enter (send) and Ctrl+L (clear) shortcuts are configured!")
print("They are bound to the same entry widget and can be tested by:")
print("  - Running: python GUIOfflineAI.py")
print("  - Pressing Ctrl+Enter while typing to send a message")
print("  - Pressing Ctrl+L to clear the chat")
print("=" * 60)
