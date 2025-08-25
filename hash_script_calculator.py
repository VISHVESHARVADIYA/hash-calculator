import hashlib

def calculate_hash(file_path):
    hashes = {
        'md5': hashlib.md5(),
        'sha1': hashlib.sha1(),
        'sha256': hashlib.sha256(),
    }

    with open(file_path, 'rb') as f:
        while chunk := f.read(8192):
            for algo in hashes.values():
                algo.update(chunk)

    return {name: h.hexdigest() for name, h in hashes.items()}
    
malware_file = r'path_to_your_malware_file'

hash_results = calculate_hash(malware_file)

for name, hash_val in hash_results.items():
    print(f"{name}: {hash_val}")