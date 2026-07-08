import hashlib
import json

# Function to calculate SHA-256 hash
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


# Files to protect
files = {
    "model.pkl": calculate_hash("model.pkl"),
    "vectorizer.pkl": calculate_hash("vectorizer.pkl")
}

# Save hashes
with open("hashes.json", "w") as f:
    json.dump(files, f, indent=4)

print("✅ Hashes generated successfully!")