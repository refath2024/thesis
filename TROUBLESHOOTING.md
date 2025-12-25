# 🔧 Troubleshooting Guide

## Common Issues and Solutions for Your Blockchain Implementation

---

## ⚠️ Issue 1: "Cannot connect to blockchain"

### Error Message:
```
ConnectionError: Failed to connect to blockchain at http://127.0.0.1:8545
```

### Solution:
The blockchain node is not running. Start it:

```bash
cd /home/engr/thesis/block_chain
npx hardhat node
```

**Keep this terminal open!** The blockchain must be running for Python scripts to work.

---

## ⚠️ Issue 2: "Contract not found" or "HH108 Cannot connect"

### Error Message:
```
HH108: Cannot connect to the network localhost
```

### Solution:
1. Make sure blockchain is running (see Issue 1)
2. Redeploy the contract:

```bash
cd /home/engr/thesis/block_chain
npx hardhat run scripts/deploy.js --network localhost
```

3. Check that `deployment-info.json` exists and has correct address

---

## ⚠️ Issue 3: Python Import Errors

### Error Message:
```
ModuleNotFoundError: No module named 'web3'
```

### Solution:
Activate the virtual environment:

```bash
cd /home/engr/thesis
source blockchain_venv/bin/activate
```

Then run your script again. You should see `(blockchain_venv)` in your terminal prompt.

---

## ⚠️ Issue 4: "Document already registered"

### Error Message:
```
Error: Document already registered
```

### Solution:
This is expected behavior - each document can only be registered once. Options:

1. **Use a different document**: Register a new document with different content
2. **Restart blockchain**: This resets all data
   ```bash
   # Stop blockchain (Ctrl+C in blockchain terminal)
   # Start it again
   npx hardhat node
   # Redeploy contract
   npx hardhat run scripts/deploy.js --network localhost
   ```

---

## ⚠️ Issue 5: Tests Failing

### Error Message:
```
Error: Test failed / X tests failing
```

### Solution:
1. Make sure blockchain is NOT running when testing (tests use their own temporary blockchain)
2. Run tests fresh:
   ```bash
   cd /home/engr/thesis/block_chain
   # Stop any running blockchain first!
   npx hardhat test
   ```

3. If still failing, clean and rebuild:
   ```bash
   rm -rf artifacts cache
   npx hardhat compile
   npx hardhat test
   ```

---

## ⚠️ Issue 6: "Nonce too high" or Transaction Errors

### Error Message:
```
Error: Nonce too high. Expected nonce to be X but got Y
```

### Solution:
Restart the blockchain node. This resets the transaction nonce:

```bash
# In blockchain terminal, press Ctrl+C
# Then start again
npx hardhat node
```

Then redeploy:
```bash
npx hardhat run scripts/deploy.js --network localhost
```

---

## ⚠️ Issue 7: Port Already in Use

### Error Message:
```
Error: listen EADDRINUSE: address already in use :::8545
```

### Solution:
Another process is using port 8545. Find and kill it:

```bash
# Find the process
lsof -i :8545

# Kill it (replace PID with actual process ID)
kill -9 PID

# Or use pkill
pkill -f "hardhat node"

# Then start blockchain again
npx hardhat node
```

---

## ⚠️ Issue 8: Python Script Hangs

### Symptom:
Python script starts but never completes

### Solution:
1. **Check blockchain is running**:
   ```bash
   curl http://127.0.0.1:8545 -X POST -H "Content-Type: application/json" \
     --data '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'
   ```
   Should return a JSON response

2. **Check contract is deployed**:
   ```bash
   cat /home/engr/thesis/block_chain/deployment-info.json
   ```
   Should show contract address

3. **Restart everything**:
   - Stop Python script (Ctrl+C)
   - Stop blockchain (Ctrl+C in blockchain terminal)
   - Start blockchain fresh
   - Redeploy contract
   - Run Python script again

---

## ⚠️ Issue 9: "No module named 'blockchain_connector'"

### Error Message:
```
ModuleNotFoundError: No module named 'blockchain_connector'
```

### Solution:
Make sure you're running from the correct directory:

```bash
cd /home/engr/thesis
source blockchain_venv/bin/activate
python demo_workflow.py
```

The file `blockchain_connector.py` must be in the current directory.

---

## ⚠️ Issue 10: "File not found" for deployment-info.json

### Error Message:
```
FileNotFoundError: [Errno 2] No such file or directory: 'block_chain/deployment-info.json'
```

### Solution:
Contract hasn't been deployed. Deploy it:

```bash
cd /home/engr/thesis/block_chain
npx hardhat node  # In one terminal

# In another terminal:
cd /home/engr/thesis/block_chain
npx hardhat run scripts/deploy.js --network localhost
```

This creates the `deployment-info.json` file.

---

## 🔄 Complete Reset Procedure

If nothing works, do a complete reset:

### Step 1: Stop Everything
```bash
# Press Ctrl+C in all terminals
# Kill any hanging processes
pkill -f "hardhat node"
pkill -f "python"
```

### Step 2: Clean Build Artifacts
```bash
cd /home/engr/thesis/block_chain
rm -rf artifacts cache deployment-info.json
```

### Step 3: Reinstall Dependencies (if needed)
```bash
npm install --legacy-peer-deps
```

### Step 4: Rebuild
```bash
npx hardhat compile
```

### Step 5: Start Fresh
```bash
# Terminal 1: Start blockchain
npx hardhat node

# Terminal 2: Deploy contract
npx hardhat run scripts/deploy.js --network localhost

# Terminal 3: Run your Python script
cd /home/engr/thesis
source blockchain_venv/bin/activate
python demo_workflow.py
```

---

## 🧪 Verification Commands

### Check if blockchain is running:
```bash
curl http://127.0.0.1:8545
```
Should NOT get "Connection refused"

### Check if contract is deployed:
```bash
cat /home/engr/thesis/block_chain/deployment-info.json
```
Should show contract address

### Check Python environment:
```bash
source blockchain_venv/bin/activate
python -c "import web3; print('✅ Web3.py is installed')"
```
Should print success message

### Check Node.js version:
```bash
node --version
npm --version
```
Should show Node v18+ and npm 9+

### Run tests:
```bash
cd /home/engr/thesis/block_chain
npx hardhat test
```
Should show 17 tests passing

---

## 📋 Diagnostic Checklist

Before asking for help, verify:

- [ ] Blockchain is running (`npx hardhat node` in terminal)
- [ ] Contract is deployed (check `deployment-info.json` exists)
- [ ] Python virtual environment is activated (see `(blockchain_venv)` in prompt)
- [ ] You're in the correct directory (`/home/engr/thesis`)
- [ ] Tests pass (`npx hardhat test` shows 17 passing)
- [ ] No processes using port 8545 (`lsof -i :8545`)

---

## 🆘 Emergency Fixes

### Nuclear Option: Complete Reinstall

If absolutely nothing works:

```bash
# 1. Backup your code
cd /home/engr/thesis
cp blockchain_connector.py ~/backup/
cp demo_workflow.py ~/backup/
cp block_chain/contracts/DocumentVerification.sol ~/backup/

# 2. Remove everything
rm -rf block_chain/node_modules
rm -rf block_chain/artifacts
rm -rf block_chain/cache
rm -rf blockchain_venv

# 3. Reinstall
cd block_chain
npm install --legacy-peer-deps

# 4. Recreate Python environment
cd /home/engr/thesis
python3 -m venv blockchain_venv
source blockchain_venv/bin/activate
pip install web3 python-dotenv

# 5. Recompile and deploy
cd block_chain
npx hardhat compile
npx hardhat node  # In one terminal
npx hardhat run scripts/deploy.js --network localhost  # In another

# 6. Test
npx hardhat test
python ~/blockchain_connector.py
```

---

## 💡 Tips for Smooth Operation

### 1. Always Start Blockchain First
Before running any Python script, ensure the blockchain is running:
```bash
npx hardhat node
```

### 2. Keep Blockchain Terminal Open
Don't close the terminal running `npx hardhat node`. It needs to stay open.

### 3. Activate Virtual Environment
Always activate the Python environment before running scripts:
```bash
source blockchain_venv/bin/activate
```

### 4. One Blockchain at a Time
Only run ONE instance of `npx hardhat node`. Multiple instances will conflict.

### 5. Save Contract Address
The contract address in `deployment-info.json` is important. Don't delete it.

### 6. Regular Testing
Run tests regularly to ensure everything works:
```bash
npx hardhat test
```

---

## 📞 Quick Reference

### Start System:
```bash
# Terminal 1
cd /home/engr/thesis/block_chain && npx hardhat node

# Terminal 2
cd /home/engr/thesis && source blockchain_venv/bin/activate && python demo_workflow.py
```

### Stop System:
```bash
# Press Ctrl+C in both terminals
```

### Run Tests:
```bash
cd /home/engr/thesis/block_chain && npx hardhat test
```

### Redeploy Contract:
```bash
cd /home/engr/thesis/block_chain
npx hardhat run scripts/deploy.js --network localhost
```

---

## 🎯 Common Workflow Issues

### Issue: "Everything was working, now it's not"

**Likely Cause**: Blockchain restarted (which resets all data)

**Solution**: Redeploy the contract when you restart the blockchain

### Issue: "Script works once, then fails"

**Likely Cause**: Trying to register same document twice

**Solution**: Use different document content/name, or restart blockchain

### Issue: "Tests pass but Python fails"

**Likely Cause**: Blockchain not running

**Solution**: Start blockchain (`npx hardhat node`)

---

**✅ Most issues can be solved by restarting the blockchain and redeploying the contract!**

If you encounter an issue not listed here, check:
1. Blockchain is running
2. Contract is deployed
3. Python environment is activated
4. You're in the correct directory

---

Good luck! 🚀
