# 🔐 IBM Quantum Setup Guide

## 🚨 **SECURITY WARNING**

**NEVER share your IBM Quantum API token in code or commit it to version control!**

The token you shared (`kpO0NoYLsmn8o8ZSLX0Xyp_NAIWQUAhfiDCcyttlGdR6`) should be **immediately revoked** and replaced.

---

## 📋 **Setup Instructions**

### **1. Get Your IBM Quantum Token**

1. Go to [IBM Quantum Experience](https://quantum-computing.ibm.com/account)
2. Sign in or create an account
3. Go to "Account" → "API Token"
4. Generate a new token
5. **Copy the token** (you'll only see it once!)

### **2. Secure Token Storage**

Create a `.env` file in your project root:

```bash
# .env file (NEVER commit this file!)
IBMQ_TOKEN=your_new_token_here
IBMQ_BACKEND=ibmq_manila
USE_IBM_QUANTUM=true
```

### **3. Install Dependencies**

```bash
pip install -r requirements_advanced.txt
```

### **4. Test Setup**

```bash
python ibmq_setup.py
```

---

## 🔧 **Available IBM Quantum Backends**

| Backend | Qubits | Status | Best For |
|---------|--------|--------|----------|
| `ibmq_manila` | 5 | 🟢 Stable | Small circuits |
| `ibmq_lima` | 5 | 🟢 Stable | Testing |
| `ibmq_belem` | 5 | 🟢 Stable | Development |
| `ibmq_quito` | 5 | 🟢 Stable | Education |
| `ibmq_oslo` | 7 | 🟡 Beta | Medium circuits |

---

## 🚀 **Integration with Fraud Detection**

The system will automatically:

1. **Check for IBM Quantum token** on startup
2. **Use IBM Quantum backends** if available
3. **Fall back to local simulator** if not configured
4. **Provide real quantum results** for fraud detection

### **Benefits of IBM Quantum:**

- **Real quantum hardware** instead of simulation
- **Quantum noise and decoherence** for realistic results
- **Access to latest quantum algorithms**
- **Production-ready quantum computing**

---

## 🔒 **Security Best Practices**

### **✅ DO:**
- Store tokens in `.env` files
- Add `.env` to `.gitignore`
- Use environment variables
- Rotate tokens regularly
- Monitor token usage

### **❌ DON'T:**
- Hardcode tokens in source code
- Commit tokens to version control
- Share tokens in chat/messages
- Use tokens in public repositories
- Store tokens in plain text files

---

## 🛠️ **Troubleshooting**

### **Token Not Found**
```
❌ IBMQ_TOKEN not found in environment variables
```
**Solution:** Create `.env` file with your token

### **Import Error**
```
❌ Qiskit IBMQ not available
```
**Solution:** Install with `pip install qiskit[ibmq]`

### **Authentication Failed**
```
❌ IBM Quantum setup failed: Invalid token
```
**Solution:** Generate a new token from IBM Quantum

### **Backend Unavailable**
```
❌ Backend ibmq_manila not available
```
**Solution:** Check backend status or use a different backend

---

## 📊 **Performance Comparison**

| Feature | Local Simulator | IBM Quantum |
|---------|----------------|-------------|
| **Speed** | ⚡ Fast | 🐌 Slower (queue) |
| **Accuracy** | 🎯 Perfect | 🎯 Realistic |
| **Cost** | 💰 Free | 💰 Free tier |
| **Availability** | ✅ Always | ⏰ Queue time |
| **Quantum Effects** | ❌ None | ✅ Real |

---

## 🎯 **Recommended Usage**

### **Development/Testing:**
- Use local simulator for fast iteration
- Test with IBM Quantum occasionally

### **Production/Demo:**
- Use IBM Quantum for real quantum results
- Show actual quantum hardware execution

### **Hackathon:**
- Start with local simulator
- Switch to IBM Quantum for final demo
- Impress judges with real quantum computing!

---

## 🔗 **Useful Links**

- [IBM Quantum Experience](https://quantum-computing.ibm.com/)
- [Qiskit Documentation](https://qiskit.org/documentation/)
- [IBM Quantum Backends](https://quantum-computing.ibm.com/services/resources)
- [Token Management](https://quantum-computing.ibm.com/account)

---

## 🎉 **Success Message**

When properly configured, you'll see:

```
✅ IBM Quantum access configured successfully!
   Provider: <qiskit.providers.ibmq.ibmqprovider.IBMQProvider>
   
🔧 Available backends (5):
   🟢 ibmq_manila - 5 qubits
   🟢 ibmq_lima - 5 qubits
   🟢 ibmq_belem - 5 qubits
   🟢 ibmq_quito - 5 qubits
   🟢 ibmq_oslo - 7 qubits

✅ IBM Quantum test successful!
   Circuit executed on: ibmq_manila
   Results: {'00': 512, '11': 488}
```

**Your quantum fraud detection system is now powered by real quantum hardware!** 🚀
