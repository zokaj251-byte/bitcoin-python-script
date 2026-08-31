#!/usr/bin/env python3
"""
Simple Bitcoin Proof of Work (Mining) Simulation
Educational example showing how Bitcoin mining works
"""

import hashlib
import time

def mine(block_number, transactions, previous_hash, prefix_zeros):
    """Simulate mining by finding a nonce that produces a hash with leading zeros"""
    prefix_str = '0' * prefix_zeros
    nonce = 0
    
    print(f"Mining block {block_number} with difficulty {prefix_zeros}...")
    start_time = time.time()
    
    while True:
        text = str(block_number) + transactions + previous_hash + str(nonce)
        new_hash = hashlib.sha256(text.encode('utf-8')).hexdigest()
        
        if new_hash.startswith(prefix_str):
            elapsed_time = time.time() - start_time
            print(f"\n✓ Successfully mined!")
            print(f"  Nonce: {nonce}")
            print(f"  Hash: {new_hash}")
            print(f"  Time taken: {elapsed_time:.2f} seconds")
            return new_hash
        
        nonce += 1
        
        # Progress indicator
        if nonce % 10000 == 0:
            print(f"  Attempts: {nonce:,}")

if __name__ == '__main__':
    block_number = 1
    transactions = 'Alice pays Bob 10 BTC, Charlie pays David 5 BTC'
    previous_hash = 'abcd1234efgh5678ijkl9999'
    
    print("=" * 50)
    print("Bitcoin Proof of Work Simulation")
    print("=" * 50)
    
    # Try different difficulty levels
    for difficulty in [2, 3, 4]:
        print(f"\n--- Difficulty: {difficulty} leading zeros ---")
        new_block_hash = mine(block_number, transactions, previous_hash, difficulty)
        block_number += 1
