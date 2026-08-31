#!/usr/bin/env python3
"""
Bitcoin Network Queries using Public APIs
No authentication needed - read-only operations
"""

import requests
import json
from datetime import datetime

class BitcoinAPI:
    """Query Bitcoin blockchain and price data"""
    
    def __init__(self):
        self.blockchain_api = "https://blockchain.info"
        self.coindesk_api = "https://api.coindesk.com"
    
    def get_block_count(self):
        """Get current block height"""
        try:
            url = f"{self.blockchain_api}/q/getblockcount"
            response = requests.get(url, timeout=5)
            block_count = int(response.text)
            return block_count
        except Exception as e:
            print(f"Error fetching block count: {e}")
            return None
    
    def get_address_balance(self, address):
        """Get balance for a Bitcoin address (in satoshis)"""
        try:
            url = f"{self.blockchain_api}/q/addressbalance/{address}"
            response = requests.get(url, timeout=5)
            balance_satoshi = int(response.text)
            balance_btc = balance_satoshi / 100000000
            return {'satoshis': balance_satoshi, 'btc': balance_btc}
        except Exception as e:
            print(f"Error fetching address balance: {e}")
            return None
    
    def get_address_transactions(self, address):
        """Get recent transactions for an address"""
        try:
            url = f"{self.blockchain_api}/address/{address}?format=json"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            transactions = []
            for tx in data.get('txs', [])[:10]:  # Last 10 transactions
                transactions.append({
                    'hash': tx['hash'],
                    'time': datetime.fromtimestamp(tx['time']).strftime('%Y-%m-%d %H:%M:%S'),
                    'result': tx['result'] / 100000000  # Convert to BTC
                })
            
            return transactions
        except Exception as e:
            print(f"Error fetching transactions: {e}")
            return None
    
    def get_btc_price(self):
        """Get current Bitcoin price in USD and other currencies"""
        try:
            url = f"{self.coindesk_api}/v1/bpi/currentprice/BTC.json"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            return {
                'USD': data['bpi']['USD']['rate'],
                'GBP': data['bpi']['GBP']['rate'],
                'EUR': data['bpi']['EUR']['rate'],
                'timestamp': data['time']['updated']
            }
        except Exception as e:
            print(f"Error fetching price: {e}")
            return None
    
    def get_network_stats(self):
        """Get Bitcoin network statistics"""
        try:
            url = f"{self.blockchain_api}/q/getdifficulty"
            difficulty = requests.get(url, timeout=5).text
            
            url = f"{self.blockchain_api}/q/hashrate"
            hashrate = requests.get(url, timeout=5).text
            
            return {
                'difficulty': difficulty,
                'hashrate': hashrate
            }
        except Exception as e:
            print(f"Error fetching network stats: {e}")
            return None

if __name__ == '__main__':
    api = BitcoinAPI()
    
    print("\n" + "="*60)
    print("Bitcoin Network Information")
    print("="*60)
    
    # Get block count
    print("\n[Block Information]")
    block_count = api.get_block_count()
    if block_count:
        print(f"Current Block Height: {block_count:,}")
    
    # Get Bitcoin price
    print("\n[Bitcoin Price]")
    price = api.get_btc_price()
    if price:
        print(f"USD: ${price['USD']}")
        print(f"GBP: £{price['GBP']}")
        print(f"EUR: €{price['EUR']}")
        print(f"Updated: {price['timestamp']}")
    
    # Example address (Satoshi's genesis block address - contains 0 BTC)
    print("\n[Example Address Balance]")
    example_address = "1A1z7agoat4DLuc3EGyig5G6yMmiy7x7Cm"
    balance = api.get_address_balance(example_address)
    if balance:
        print(f"Address: {example_address}")
        print(f"Balance: {balance['btc']} BTC ({balance['satoshis']:,} satoshis)")
    
    # Get network stats
    print("\n[Network Statistics]")
    stats = api.get_network_stats()
    if stats:
        print(f"Difficulty: {stats['difficulty']}")
        print(f"Hashrate: {stats['hashrate']} H/s")
    
    print("\n" + "="*60)
