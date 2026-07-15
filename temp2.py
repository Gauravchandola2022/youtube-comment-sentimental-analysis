import random
import time

# 1. The Ciphertext provided in your challenge
cipher_hex = "f60d1ef6307bc56ed4f3f8fe41ea9b9e87eb76aed88dcbd644e1083b601303b923ebba81ca"
cipher_bytes = bytes.fromhex(cipher_hex)

# 2. Known Plaintext (The flag format)
# We assume the flag starts with this. The script looks for a seed that produces this output.
expected_prefix = b"HQX{"

def crack_seed():
    # We search backwards from the current time.
    # Adjust 'start_time' if the challenge is very old (e.g., created years ago).
    # Current Unix time is approx 1.7 Billion.
    current_time = int(time.time())
    
    # Search range: Look back 3 years (approx 100 million seconds) to be safe.
    # If the challenge is new, it will find it instantly.
    print(f"[-] Brute-forcing seeds starting from {current_time} and going backwards...")
    
    for t in range(current_time, current_time - 100000000, -1):
        # Reseed the generator with the guessed timestamp
        random.seed(t)
        
        # Optimization: We don't need to generate the whole key yet.
        # Just check the first 4 bytes against "HQX{"
        match = True
        for i in range(len(expected_prefix)):
            # Generate the random byte exactly as the challenge code did
            k = int(random.random() * 256)
            
            # XOR verify: Plaintext = Cipher ^ Key
            if (cipher_bytes[i] ^ k) != expected_prefix[i]:
                match = False
                break
        
        # If the first 4 bytes matched, we likely found the correct seed!
        if match:
            print(f"[+] FOUND SEED: {t}")
            
            # Reset seed to generate the FULL keystream
            random.seed(t)
            full_keystream = [int(random.random() * 256) for _ in range(len(cipher_bytes))]
            
            # Decrypt the whole string
            decrypted = bytes([c ^ k for c, k in zip(cipher_bytes, full_keystream)])
            print(f"\n🚩 FLAG: {decrypted.decode()}")
            return

    print("[-] Seed not found in the search range. Try widening the range.")

if __name__ == "__main__":
    crack_seed()