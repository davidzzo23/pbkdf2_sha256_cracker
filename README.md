# pbkdf2_sha256_cracker
Cracks PBKDF2-SHA256 hashes using a wordlist, supporting multiple hashes from input file.

## Basic usage

```bash
$ python3 pbkdf2-sha256_cracker_2.py -i pbkdf2.hash -w /usr/share/wordlists/rockyou.txt 
Cracking hash: pbkdf2:sha256:600000$AMtzteQIG7yAbZIa$0673ad90a0b4afb19d662336f0fce3a9edd0b7b19193717be28ce4d66c887133

Algorithm: sha256, Iterations: 600000, Salt: AMtzteQIG7yAbZIa
Password found: iloveyou1
```
