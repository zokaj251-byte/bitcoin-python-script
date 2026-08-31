#!/usr/bin/env python3
"""
Bitcoin Wallet Manager using 'bit' library
Simple wallet creation, balance checking, and transaction management
"""

import json
import os
from bit import PrivateKey, wif_to_key
from bit.exceptions import InsufficientFunds

class BitcoinWallet:
    """Simple Bitcoin wallet manager"""
    
    def __init__(self, private_key=None, testnet=False):
        """
        Initialize wallet
        Args:
            private_key: Optional WIF private key to import
            testnet: Use Bitcoin testnet (default: False for mainnet)
        """
        if private_key:
            self.key = wif_to_key(private_key, testnet=testnet)
        else:
            self.key = PrivateKey(testnet=testnet)
        
        self.testnet = testnet
    
    def get_address(self):
        """Get wallet address"""
        return self.key.address
    
    def get_private_key(self):
        """Get private key in WIF format (KEEP SECURE!)"""
        return self.key.wif
    
    def get_public_key(self):
        """Get public key"""
        return self.key.public_key
    
    def get_balance(self):
        """Get wallet balance in BTC"""
        try:
            balance_satoshi = self.key.get_balance()
            balance_btc = balance_satoshi / 100000000
            return {'satoshis': balance_satoshi, 'btc': balance_btc}
        except Exception as e:
            print(f"Error fetching balance: {e}")
            return None
    
    def get_transactions(self):
        """Get transaction history"""
        try:
            return self.key.get_transactions()
        except Exception as e:
            print(f"Error fetching transactions: {e}")
            return []
    
    def send_transaction(self, recipient, amount_satoshi, fee='medium'):
        """
        Send Bitcoin to an address
        Args:
            recipient: Recipient's Bitcoin address
            amount_satoshi: Amount in satoshis
            fee: 'slow', 'medium', or 'fast'
        """
        try:
            tx_hash = self.key.send(
                [(recipient, amount_satoshi, 'satoshi')],
                fee=fee
            )
            return {'success': True, 'tx_hash': tx_hash}
        except InsufficientFunds:
            return {'success': False, 'error': 'Insufficient funds'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def export_wallet(self, filename, include_private=True):
        """Export wallet info to JSON file"""
        wallet_data = {
            'address': self.get_address(),
            'public_key': self.get_public_key(),
            'network': 'testnet' if self.testnet else 'mainnet',
            'created_at': str(__import__('datetime').datetime.now())
        }
        
        if include_private:
            wallet_data['private_key'] = self.get_private_key()
            print("\n⚠️  WARNING: Private key included in export!")
            print("   Keep this file secure and never share it.\n")
        
        with open(filename, 'w') as f:
            json.dump(wallet_data, f, indent=2)
        
        return filename
    
    def import_wallet(self, filename):
        """Import wallet from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            if 'private_key' in data:
                self.key = wif_to_key(data['private_key'], testnet=self.testnet)
                return True
            else:
                print("No private key found in file")
                return False
        except Exception as e:
            print(f"Error importing wallet: {e}")
            return False
    
    def display_info(self):
        """Display wallet information"""
        print("\n" + "="*60)
        print("Bitcoin Wallet Information")
        print("="*60)
        print(f"Network: {'TESTNET' if self.testnet else 'MAINNET'}")
        print(f"Address: {self.get_address()}")
        print(f"Public Key: {self.get_public_key()}")
        
        balance = self.get_balance()
        if balance:
            print(f"\nBalance:")
            print(f"  {balance['btc']} BTC")
            print(f"  {balance['satoshis']:,} satoshis")
        
        transactions = self.get_transactions()
        print(f"\nTransactions: {len(transactions)}")
        print("="*60 + "\n")

if __name__ == '__main__':
    # Create a new testnet wallet (for testing)
    print("\n🔑 Creating new Bitcoin testnet wallet...\n")
    wallet = BitcoinWallet(testnet=True)
    
    # Display wallet info
    wallet.display_info()
    
    print("📝 Important Security Notes:")
    print("  • NEVER share your private key")
    print("  • NEVER commit private keys to git")
    print("  • Back up your private key securely")
    print("  • Use testnet for testing (no real money)")
    print("  • Get testnet Bitcoin from: https://testnet-faucet.mempool.co/")
    
    # Export wallet (for backup)
    print("\n💾 Exporting wallet to wallet_backup.json...")
    wallet.export_wallet('wallet_backup.json', include_private=True)
    print("   Done!")
