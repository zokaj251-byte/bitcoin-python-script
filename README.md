# Bitcoin Python Scripts

A collection of Python scripts for learning and interacting with the Bitcoin network.

## 📋 Contents

### 1. `1_simple_proof_of_work.py`
Simulates Bitcoin mining by finding a nonce that produces a hash with leading zeros.

**What it does:**
- Demonstrates the Proof of Work concept
- Shows how mining difficulty affects computation time
- Educational purposes only

**Run it:**
```bash
python 1_simple_proof_of_work.py
```

**Output:**
```
Mining block 1 with difficulty 2...
✓ Successfully mined!
  Nonce: 1234
  Hash: 00abc123...
  Time taken: 0.25 seconds
```

---

### 2. `2_bitcoin_api_queries.py`
Queries public Bitcoin APIs to get network information, prices, and address data.

**What it does:**
- Fetches current Bitcoin price (USD, GBP, EUR)
- Gets block height and network statistics
- Looks up address balances and transaction history
- No authentication needed

**Run it:**
```bash
python 2_bitcoin_api_queries.py
```

**Output:**
```
============================================================
Bitcoin Network Information
============================================================

[Block Information]
Current Block Height: 820,123

[Bitcoin Price]
USD: $42,500.00
GBP: £33,500.00
EUR: €38,200.00
Updated: Dec 30, 2024

[Example Address Balance]
Address: 1A1z7agoat4DLuc3EGyig5G6yMmiy7x7Cm
Balance: 0.0 BTC

[Network Statistics]
Difficulty: 84,124,856,311,826
Hashrate: 650,000,000,000,000,000 H/s
```

---

### 3. `3_wallet_manager.py`
Manages Bitcoin wallets - create, check balance, view transactions.

**What it does:**
- Creates new Bitcoin wallets
- Imports existing wallets from private keys
- Checks wallet balance
- Sends transactions (testnet)
- Exports wallets for backup

**Run it:**
```bash
python 3_wallet_manager.py
```

**Key Features:**
```python
# Create new wallet
wallet = BitcoinWallet(testnet=True)

# Get address and balance
address = wallet.get_address()
balance = wallet.get_balance()

# Send transaction
result = wallet.send_transaction('recipient_address', 10000)

# Export for backup
wallet.export_wallet('backup.json')
```

---

## 🚀 Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/zokaj251-byte/bitcoin-python-script.git
cd bitcoin-python-script
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run a script:**
```bash
python 2_bitcoin_api_queries.py
```

---

## 📦 Dependencies

- **requests** - HTTP library for API calls
- **bit** - Bitcoin library for wallet management
- **bitcoinlib** - Advanced Bitcoin utilities
- **python-dotenv** - Environment variable management

---

## 🔐 Security Tips

⚠️ **IMPORTANT:**

1. **Never commit private keys** to git
   - Use `.env` files and add them to `.gitignore`
   - Example provided in `.env.example`

2. **Use testnet for testing**
   - Testnet Bitcoin has no real value
   - Get testnet BTC from: https://testnet-faucet.mempool.co/

3. **Keep private keys secure**
   - Store backups in secure locations
   - Never share or expose your private key
   - Use hardware wallets for real funds

4. **Verify addresses carefully**
   - Always double-check recipient addresses
   - Bitcoin transactions are irreversible

---

## 📖 How to Use

### Query Bitcoin Network
```python
from __main__ import BitcoinAPI

api = BitcoinAPI()

# Get price
price = api.get_btc_price()
print(f"BTC Price: ${price['USD']}")

# Check address balance
balance = api.get_address_balance('1A1z7agoat4DLuc3EGyig5G6yMmiy7x7Cm')
print(f"Balance: {balance['btc']} BTC")
```

### Manage Wallet
```python
from __main__ import BitcoinWallet

# Create testnet wallet
wallet = BitcoinWallet(testnet=True)

# Display info
wallet.display_info()

# Get balance
balance = wallet.get_balance()
print(f"Balance: {balance['btc']} BTC")

# Send transaction (if you have testnet Bitcoin)
result = wallet.send_transaction(
    recipient='recipient_address',
    amount_satoshi=100000,  # 0.001 BTC
    fee='medium'
)
```

---

## 🧪 Testing on Testnet

### Get Testnet Bitcoin
Visit: https://testnet-faucet.mempool.co/

1. Enter your testnet address
2. Click "Get coins"
3. Receive 1 testnet BTC (no real value)

---

## 📚 Learning Resources

- [Bitcoin.org](https://bitcoin.org/)
- [Bitcoin Whitepaper](https://bitcoin.org/bitcoin.pdf)
- [Mastering Bitcoin (Book)](https://github.com/bitcoinbook/bitcoinbook)
- [bit Library Docs](https://bit.readthedocs.io/)
- [bitcoinlib Docs](https://bitcoinlib.readthedocs.io/)

---

## ⚠️ Disclaimer

These scripts are for **educational purposes only**. 

- Always test with testnet before using mainnet
- Use at your own risk
- Never store real funds using these scripts
- For production use, employ professional security practices
- Consider using hardware wallets for storing Bitcoin

---

## 💡 Next Steps

1. **Run the API script** to explore Bitcoin data
2. **Create a testnet wallet** to learn wallet management
3. **Simulate mining** to understand Proof of Work
4. **Build on these examples** with your own features

---

## 📝 License

MIT License - Feel free to use and modify

---

## 🤝 Contributing

Feel free to fork and submit pull requests with improvements!

---

## ❓ Troubleshooting

### "pip: command not found"
```bash
python -m pip install -r requirements.txt
```

### "bit" module not found
```bash
pip install --upgrade bit
```

### "requests" timeout
The APIs might be slow. Add more timeout or try again:
```python
response = requests.get(url, timeout=10)
```

### "Address has no transactions"
Normal for new addresses. Get testnet BTC from the faucet.

---

**Created:** December 2024
**Updated:** December 2024
