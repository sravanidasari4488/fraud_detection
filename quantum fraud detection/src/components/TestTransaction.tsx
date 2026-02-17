import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Zap, AlertTriangle, CheckCircle, Clock, Loader2 } from 'lucide-react';
import { TestTransaction as TestTransactionType, TestResult } from '../types';
import toast from 'react-hot-toast';

const TestTransaction: React.FC = () => {
  const [formData, setFormData] = useState<TestTransactionType>({
    amount: 6225000, // 75,000 USD = 6,225,000 INR
    location: 'Cayman Islands',
    merchant: 'Offshore Bank',
    user_age: 28,
    hour: 2,
    transaction_type: 'BANK_TRANSFER',
  });

  const [result, setResult] = useState<TestResult | null>(null);
  const [loading, setLoading] = useState(false);

  const handleInputChange = (field: keyof TestTransactionType, value: string | number) => {
    setFormData(prev => ({
      ...prev,
      [field]: value,
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch('/api/detect', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      setResult(data);
      
      if (data.fraud_status === 'FRAUD' || data.fraud_status === 'HIGH_RISK') {
        toast.error(`🚨 Fraud Detected: ${data.fraud_status}`);
      } else {
        toast.success(`✅ Transaction ${data.fraud_status}`);
      }
    } catch (error) {
      console.error('Error testing transaction:', error);
      toast.error('❌ Failed to test transaction. Make sure the backend is running.');
      
      // Mock result for demo
      const mockResult: TestResult = {
        fraud_status: formData.amount > 50000 ? 'SUSPICIOUS' : 'NORMAL',
        quantum_score: Math.random(),
        final_score: Math.random(),
        processing_time: 0.001 + Math.random() * 0.002,
        confidence: 0.7 + Math.random() * 0.3,
      };
      setResult(mockResult);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'NORMAL': return 'text-green-400';
      case 'SUSPICIOUS': return 'text-yellow-400';
      case 'HIGH_RISK': return 'text-orange-400';
      case 'FRAUD': return 'text-red-400';
      default: return 'text-gray-400';
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'NORMAL': return <CheckCircle className="w-5 h-5" />;
      case 'SUSPICIOUS': return <AlertTriangle className="w-5 h-5" />;
      case 'HIGH_RISK': return <AlertTriangle className="w-5 h-5" />;
      case 'FRAUD': return <AlertTriangle className="w-5 h-5" />;
      default: return <Clock className="w-5 h-5" />;
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="max-w-4xl mx-auto space-y-6"
    >
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold mb-2 flex items-center">
          <Zap className="w-6 h-6 mr-2 text-quantum-primary" />
          Test Transaction
        </h2>
        <p className="text-gray-400 mb-6">
          Test our quantum fraud detection system with custom transaction parameters.
        </p>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                                {/* Amount */}
                    <div>
                      <label className="block text-sm font-medium text-gray-300 mb-2">
                        Amount (₹)
                      </label>
                      <input
                        type="number"
                        value={formData.amount}
                        onChange={(e) => handleInputChange('amount', parseFloat(e.target.value))}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:border-quantum-primary focus:ring-1 focus:ring-quantum-primary"
                        placeholder="Enter amount in Indian Rupees"
                        required
                      />
                    </div>

            {/* Location */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Location
              </label>
              <select
                value={formData.location}
                onChange={(e) => handleInputChange('location', e.target.value)}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:border-quantum-primary focus:ring-1 focus:ring-quantum-primary"
              >
                <option value="Cayman Islands">Cayman Islands</option>
                <option value="New York">New York</option>
                <option value="London">London</option>
                <option value="Singapore">Singapore</option>
                <option value="Mauritius">Mauritius</option>
                <option value="Panama">Panama</option>
                <option value="Seychelles">Seychelles</option>
              </select>
            </div>

            {/* Merchant */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Merchant
              </label>
              <select
                value={formData.merchant}
                onChange={(e) => handleInputChange('merchant', e.target.value)}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:border-quantum-primary focus:ring-1 focus:ring-quantum-primary"
              >
                <option value="Offshore Bank">Offshore Bank</option>
                <option value="Online Casino">Online Casino</option>
                <option value="Cryptocurrency Exchange">Cryptocurrency Exchange</option>
                <option value="Regular Store">Regular Store</option>
                <option value="Mixer Service">Mixer Service</option>
                <option value="Gambling Site">Gambling Site</option>
                <option value="Dark Web Market">Dark Web Market</option>
              </select>
            </div>

            {/* User Age */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                User Age
              </label>
              <input
                type="number"
                value={formData.user_age}
                onChange={(e) => handleInputChange('user_age', parseInt(e.target.value))}
                min="18"
                max="100"
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:border-quantum-primary focus:ring-1 focus:ring-quantum-primary"
                placeholder="Enter age"
              />
            </div>

            {/* Hour */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Hour (0-23)
              </label>
              <input
                type="number"
                value={formData.hour}
                onChange={(e) => handleInputChange('hour', parseInt(e.target.value))}
                min="0"
                max="23"
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:border-quantum-primary focus:ring-1 focus:ring-quantum-primary"
                placeholder="Enter hour"
              />
            </div>

            {/* Transaction Type */}
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Transaction Type
              </label>
              <select
                value={formData.transaction_type}
                onChange={(e) => handleInputChange('transaction_type', e.target.value)}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:border-quantum-primary focus:ring-1 focus:ring-quantum-primary"
              >
                <option value="BANK_TRANSFER">Bank Transfer</option>
                <option value="CREDIT_CARD">Credit Card</option>
                <option value="CRYPTO">Cryptocurrency</option>
                <option value="NFT">NFT</option>
                <option value="DEFI">DeFi</option>
                <option value="WIRE_TRANSFER">Wire Transfer</option>
                <option value="CASH_DEPOSIT">Cash Deposit</option>
              </select>
            </div>
          </div>

          <motion.button
            type="submit"
            disabled={loading}
            className="w-full quantum-gradient text-black font-bold py-4 px-6 rounded-lg hover:shadow-lg transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
          >
            {loading ? (
              <div className="flex items-center justify-center">
                <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                Testing Transaction...
              </div>
            ) : (
              <div className="flex items-center justify-center">
                <Zap className="w-5 h-5 mr-2" />
                Test Fraud Detection
              </div>
            )}
          </motion.button>
        </form>
      </div>

      {/* Results */}
      {result && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="glass-card p-6"
        >
          <h3 className="text-xl font-bold mb-4 flex items-center">
            {getStatusIcon(result.fraud_status)}
            <span className={`ml-2 ${getStatusColor(result.fraud_status)}`}>
              Test Result: {result.fraud_status}
            </span>
          </h3>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="text-center p-4 bg-white/5 rounded-lg">
              <p className="text-gray-400 text-sm">Quantum Score</p>
              <p className="text-2xl font-bold text-quantum-primary">
                {(result.quantum_score * 100).toFixed(1)}%
              </p>
            </div>
            
            <div className="text-center p-4 bg-white/5 rounded-lg">
              <p className="text-gray-400 text-sm">Final Score</p>
              <p className="text-2xl font-bold text-quantum-secondary">
                {(result.final_score * 100).toFixed(1)}%
              </p>
            </div>
            
            <div className="text-center p-4 bg-white/5 rounded-lg">
              <p className="text-gray-400 text-sm">Processing Time</p>
              <p className="text-2xl font-bold text-yellow-400">
                {(result.processing_time * 1000).toFixed(2)}ms
              </p>
            </div>
            
            <div className="text-center p-4 bg-white/5 rounded-lg">
              <p className="text-gray-400 text-sm">Confidence</p>
              <p className="text-2xl font-bold text-quantum-accent">
                {(result.confidence * 100).toFixed(1)}%
              </p>
            </div>
          </div>

                            {/* Risk Analysis */}
                  <div className="mt-6 p-4 bg-white/5 rounded-lg">
                    <h4 className="font-semibold mb-2">Risk Analysis (Indian Rupees)</h4>
                    <div className="space-y-2 text-sm">
                      <div className="flex justify-between">
                        <span className="text-gray-400">Amount Risk:</span>
                        <span className={formData.amount > 4150000 ? 'text-red-400' : formData.amount > 830000 ? 'text-yellow-400' : 'text-green-400'}>
                          {formData.amount > 4150000 ? 'High' : formData.amount > 830000 ? 'Medium' : 'Low'}
                        </span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400">Location Risk:</span>
                        <span className={['Cayman Islands', 'Mauritius', 'Panama', 'Seychelles'].includes(formData.location) ? 'text-red-400' : 'text-green-400'}>
                          {['Cayman Islands', 'Mauritius', 'Panama', 'Seychelles'].includes(formData.location) ? 'High' : 'Low'}
                        </span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400">Merchant Risk:</span>
                        <span className={['Offshore Bank', 'Online Casino', 'Cryptocurrency Exchange', 'Mixer Service', 'Dark Web Market'].includes(formData.merchant) ? 'text-red-400' : 'text-green-400'}>
                          {['Offshore Bank', 'Online Casino', 'Cryptocurrency Exchange', 'Mixer Service', 'Dark Web Market'].includes(formData.merchant) ? 'High' : 'Low'}
                        </span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400">Time Risk:</span>
                        <span className={formData.hour >= 0 && formData.hour <= 4 ? 'text-red-400' : 'text-green-400'}>
                          {formData.hour >= 0 && formData.hour <= 4 ? 'High' : 'Low'}
                        </span>
                      </div>
                    </div>
                  </div>
        </motion.div>
      )}
    </motion.div>
  );
};

export default TestTransaction;
