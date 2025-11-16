import argparse
import hashlib
import binascii

def parse_hash(hash_str):
    # Format: pbkdf2:sha256:ITER$SALT$HASH
    parts = hash_str.strip().split('$')
    full_algo_part = parts[0]
    algo_parts = full_algo_part.split(':')
    algo = algo_parts[1]
    iterations = int(algo_parts[2])
    salt = parts[1]
    hash_value = parts[2]
    return algo, iterations, salt, hash_value

def crack_single_hash(hash_str, wordlist):
    algo, iterations, salt, target_hash = parse_hash(hash_str)
    print(f"Cracking hash: {hash_str}")
    print(f"Algorithm: {algo}, Iterations: {iterations}, Salt: {salt}")

    with open(wordlist, 'r', encoding='utf-8') as f:
        for line in f:
            word = line.strip()
            dk = hashlib.pbkdf2_hmac(
                algo,
                word.encode('utf-8'),
                salt.encode('utf-8'),
                iterations
            )
            test_hash = binascii.hexlify(dk).decode()
            if test_hash == target_hash:
                print(f"Password found: {word}\n")
                return word
    print("Password not found in wordlist.\n")
    return None

def crack_hashes_file(hashes_file, wordlist):
    with open(hashes_file, 'r', encoding='utf-8') as hf:
        hashes = hf.readlines()
    
    for h in hashes:
        crack_single_hash(h, wordlist)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PBKDF2-SHA256 hash cracker for multiple hashes from file")
    parser.add_argument('-i', '--input', required=True, help='File containing hashes to crack (one per line)')
    parser.add_argument('-w', '--wordlist', required=True, help='Wordlist file path')
    args = parser.parse_args()

    crack_hashes_file(args.input, args.wordlist)
