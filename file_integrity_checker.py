import os
import hashlib
import json
from datetime import datetime

BASELINE_FILE = "baseline.json"

def calculate_hash(file_path):
    """Calculate SHA256 hash of a file"""
    with open(file_path, "rb") as f:
        file_hash = hashlib.sha256()
        while chunk := f.read(8192):
            file_hash.update(chunk)
    return file_hash.hexdigest()

def create_baseline(directory):
    """Create a baseline of file hashes"""
    baseline = {}
    for root, _, files in os.walk(directory):
        for file in files:
            path = os.path.join(root, file)
            baseline[path] = calculate_hash(path)

    with open(BASELINE_FILE, "w") as f:
        json.dump(baseline, f, indent=4)

    print(f"✅ Baseline created for {len(baseline)} files.")

def check_integrity(directory):
    """Check for modified, added, or deleted files"""
    if not os.path.exists(BASELINE_FILE):
        print("⚠️ No baseline found. Please create one first.")
        return

    with open(BASELINE_FILE, "r") as f:
        old_hashes = json.load(f)

    new_hashes = {}
    for root, _, files in os.walk(directory):
        for file in files:
            path = os.path.join(root, file)
            new_hashes[path] = calculate_hash(path)

    modified = [f for f in new_hashes if f in old_hashes and old_hashes[f] != new_hashes[f]]
    added = [f for f in new_hashes if f not in old_hashes]
    deleted = [f for f in old_hashes if f not in new_hashes]

    # Save logs
    with open("integrity_log.txt", "a") as log:
        log.write(f"\n\n--- Run at {datetime.now()} ---\n")
        log.write(f"Modified: {modified}\nAdded: {added}\nDeleted: {deleted}\n")

    print("🧩 Integrity Check Complete")
    print(f"Modified: {len(modified)} | Added: {len(added)} | Deleted: {len(deleted)}")

def main():
    directory = input("Enter directory path to monitor: ")
    print("1️⃣ Create Baseline\n2️⃣ Check Integrity")
    choice = input("Enter choice (1 or 2): ")

    if choice == "1":
        create_baseline(directory)
    elif choice == "2":
        check_integrity(directory)
    else:
        print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
