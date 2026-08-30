import hashlib

# Test passwords generated for this demo only — not real credentials.
passwords = ["123456", "password", "Summer2026!", "Tr0ub4dor&3", "correct-horse-battery-staple"]

with open("hashes.txt", "w") as f:
    for i, pw in enumerate(passwords):
        h = hashlib.md5(pw.encode()).hexdigest()
        f.write(f"user{i}:{h}\n")
        print(f"{pw}: {h}")
