import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { 
  Activity, 
  AlertTriangle, 
  Clock, 
  TrendingUp, 
  Zap,
  Cpu,
  Database,
  Shield,
  Play,
  Square,
  Download
} from 'lucide-react';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler,
} from 'chart.js';
import { PerformanceMetrics, Transaction, QuantumCircuitState } from '../types';
import { useSocket } from '../hooks/useSocket';
import toast from 'react-hot-toast';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
);

const MetricCard: React.FC<{
  title: string;
  value: string | number;
  icon: React.ReactNode;
  color: string;
  trend?: number;
}> = ({ title, value, icon, color, trend }) => (
  <motion.div
    className="glass-card p-6"
    initial={{ opacity: 0, y: 20 }}
    animate={{ opacity: 1, y: 0 }}
    whileHover={{ scale: 1.02 }}
    transition={{ duration: 0.3 }}
  >
    <div className="flex items-center justify-between">
      <div>
        <p className="text-gray-400 text-sm font-medium">{title}</p>
        <p className={`text-2xl font-bold ${color}`}>{value}</p>
        {trend && (
          <p className={`text-sm ${trend > 0 ? 'text-green-400' : 'text-red-400'}`}>
            {trend > 0 ? '+' : ''}{trend}% from last hour
          </p>
        )}
      </div>
      <div className={`p-3 rounded-lg ${color.replace('text-', 'bg-').replace('-400', '-400/20')}`}>
        {icon}
      </div>
    </div>
  </motion.div>
);

const QubitVisualization: React.FC<{ circuitState: QuantumCircuitState }> = ({ circuitState }) => (
  <div className="glass-card p-6">
    <h3 className="text-lg font-semibold mb-4 flex items-center">
      <Cpu className="w-5 h-5 mr-2 text-quantum-primary" />
      Quantum Circuit State
    </h3>
    
    <div className="flex justify-center space-x-4 mb-6">
      {Array.from({ length: 6 }, (_, i) => (
        <motion.div
          key={i}
          className="qubit"
          animate={{ 
            scale: [1, 1.1, 1],
            rotate: [0, 360]
          }}
          transition={{ 
            duration: 3,
            repeat: Infinity,
            delay: i * 0.2
          }}
        >
          {i}
        </motion.div>
      ))}
    </div>
    
    <div className="grid grid-cols-2 gap-4 text-sm">
      <div className="flex justify-between">
        <span className="text-gray-400">Circuit Depth:</span>
        <span className="font-semibold">{circuitState.circuit_depth}</span>
      </div>
      <div className="flex justify-between">
        <span className="text-gray-400">Entanglement:</span>
        <span className="font-semibold">{circuitState.entanglement_measure.toFixed(3)}</span>
      </div>
      <div className="flex justify-between">
        <span className="text-gray-400">Coherence Time:</span>
        <span className="font-semibold">{circuitState.coherence_time.toFixed(1)} μs</span>
      </div>
      <div className="flex justify-between">
        <span className="text-gray-400">Error Rate:</span>
        <span className="font-semibold">{(circuitState.error_rate * 100).toFixed(3)}%</span>
      </div>
    </div>
  </div>
);

const TransactionItem: React.FC<{ transaction: Transaction }> = ({ transaction }) => {
  const getStatusColor = (status: string) => {
    switch (status) {
      case 'NORMAL': return 'bg-green-500 text-black';
      case 'SUSPICIOUS': return 'bg-yellow-500 text-black';
      case 'HIGH_RISK': return 'bg-orange-500 text-white';
      case 'FRAUD': return 'bg-red-500 text-white';
      default: return 'bg-gray-500 text-white';
    }
  };

  return (
    <motion.div
      className="glass-card p-4 mb-3"
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
      whileHover={{ x: 5 }}
    >
      <div className="flex items-center justify-between mb-2">
        <span className="font-mono text-sm text-quantum-primary">{transaction.transaction_id}</span>
        <span className={`px-2 py-1 rounded-full text-xs font-bold ${getStatusColor(transaction.fraud_status)}`}>
          {transaction.fraud_status}
        </span>
      </div>
      
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-2 text-sm">
                <div>
                  <span className="text-gray-400">Amount:</span>
                  <span className="ml-2 font-semibold">₹{transaction.amount.toLocaleString('en-IN')}</span>
                </div>
        <div>
          <span className="text-gray-400">Location:</span>
          <span className="ml-2 font-semibold">{transaction.location}</span>
        </div>
        <div>
          <span className="text-gray-400">Quantum Score:</span>
          <span className="ml-2 font-semibold">{(transaction.quantum_score * 100).toFixed(1)}%</span>
        </div>
        <div>
          <span className="text-gray-400">Time:</span>
          <span className="ml-2 font-semibold">
            {new Date(transaction.timestamp).toLocaleTimeString()}
          </span>
        </div>
      </div>
    </motion.div>
  );
};

const Dashboard: React.FC = () => {
  const [metrics, setMetrics] = useState<PerformanceMetrics>({
    total_transactions: 0,
    fraud_detected: 0,
    quantum_accuracy: 0,
    processing_time_avg: 0,
    fraud_rate: 0,
    blockchain_transactions: 0,
  });
  
  const [circuitState, setCircuitState] = useState<QuantumCircuitState>({
    circuit_depth: 0,
    entanglement_measure: 0,
    coherence_time: 0,
    error_rate: 0,
  });
  
  const [transactions, setTransactions] = useState<Transaction[]>([]);
  const [chartData, setChartData] = useState<any>({
    labels: [],
    datasets: []
  });
  
  const [transactionControl, setTransactionControl] = useState({
    isGenerating: false,
    transactionCount: 0
  });

  const socket = useSocket();

  useEffect(() => {
    if (socket) {
      socket.on('quantum_update', (data: any) => {
        setMetrics(data.performance_metrics);
        setCircuitState(data.quantum_circuit_state);
        setTransactions(data.live_transactions);
        
        // Update chart data
        const now = new Date().toLocaleTimeString();
        setChartData(prev => ({
          labels: [...prev.labels, now].slice(-20),
          datasets: [
            {
              label: 'Fraud Rate (%)',
              data: [...prev.datasets[0]?.data || [], (data.performance_metrics.fraud_rate * 100)].slice(-20),
              borderColor: '#00d4ff',
              backgroundColor: 'rgba(0, 212, 255, 0.1)',
              tension: 0.4,
              fill: true,
            },
            {
              label: 'Processing Time (ms)',
              data: [...prev.datasets[1]?.data || [], (data.performance_metrics.processing_time_avg * 1000)].slice(-20),
              borderColor: '#ff6b6b',
              backgroundColor: 'rgba(255, 107, 107, 0.1)',
              tension: 0.4,
              fill: true,
            }
          ]
        }));
      });

      return () => {
        socket.off('quantum_update');
      };
    }
  }, [socket]);

  // Mock data for demo
  useEffect(() => {
    const interval = setInterval(() => {
      if (!socket?.connected) {
        const mockMetrics: PerformanceMetrics = {
          total_transactions: Math.floor(Math.random() * 1000) + 500,
          fraud_detected: Math.floor(Math.random() * 150) + 50, // More fraud detected
          quantum_accuracy: 0.95 + Math.random() * 0.05,
          processing_time_avg: 0.001 + Math.random() * 0.002,
          fraud_rate: 0.15 + Math.random() * 0.25, // Higher fraud rate (15-40%)
          blockchain_transactions: Math.floor(Math.random() * 100) + 20,
        };
        
        const mockCircuitState: QuantumCircuitState = {
          circuit_depth: 15 + Math.floor(Math.random() * 10),
          entanglement_measure: Math.random(),
          coherence_time: 50 + Math.random() * 50,
          error_rate: 0.001 + Math.random() * 0.01,
        };
        
                        const mockTransaction: Transaction = {
                  transaction_id: `tx_${Date.now()}`,
                  timestamp: new Date().toISOString(),
                  amount: Math.floor(Math.random() * 83000000) + 83000, // 1K-1M USD in INR
                  location: ['New York', 'London', 'Singapore', 'Cayman Islands', 'Mauritius', 'Panama'][Math.floor(Math.random() * 6)],
                  merchant: ['Regular Store', 'Online Casino', 'Offshore Bank', 'Cryptocurrency Exchange', 'Gambling Site'][Math.floor(Math.random() * 5)],
                  fraud_status: ['NORMAL', 'SUSPICIOUS', 'HIGH_RISK', 'FRAUD'][Math.floor(Math.random() * 4)] as any,
                  quantum_score: Math.random(),
                };
        
        setMetrics(mockMetrics);
        setCircuitState(mockCircuitState);
        setTransactions(prev => [...prev, mockTransaction].slice(-10));
        
        // Update chart
        const now = new Date().toLocaleTimeString();
        setChartData(prev => ({
          labels: [...(prev.labels || []), now].slice(-20),
          datasets: [
            {
              label: 'Fraud Rate (%)',
              data: [...(prev.datasets[0]?.data || []), (mockMetrics.fraud_rate * 100)].slice(-20),
              borderColor: '#00d4ff',
              backgroundColor: 'rgba(0, 212, 255, 0.1)',
              tension: 0.4,
              fill: true,
            },
            {
              label: 'Processing Time (ms)',
              data: [...(prev.datasets[1]?.data || []), (mockMetrics.processing_time_avg * 1000)].slice(-20),
              borderColor: '#ff6b6b',
              backgroundColor: 'rgba(255, 107, 107, 0.1)',
              tension: 0.4,
              fill: true,
            }
          ]
        }));
      }
    }, 2000);

    return () => clearInterval(interval);
  }, [socket]);

  const startTransactionGeneration = async () => {
    try {
      const response = await fetch('/api/transactions/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
      });
      
      if (response.ok) {
        setTransactionControl(prev => ({ ...prev, isGenerating: true }));
        toast.success('🚀 Transaction generation started!');
      }
    } catch (error) {
      toast.error('❌ Failed to start transaction generation');
    }
  };

  const stopTransactionGeneration = async () => {
    try {
      const response = await fetch('/api/transactions/stop', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
      });
      
      if (response.ok) {
        setTransactionControl(prev => ({ ...prev, isGenerating: false }));
        toast.success('⏹️ Transaction generation stopped!');
      }
    } catch (error) {
      toast.error('❌ Failed to stop transaction generation');
    }
  };

  const downloadTransactions = async () => {
    try {
      const response = await fetch('/api/transactions/download');
      
      if (response.ok) {
        const data = await response.json();
        
        // Create and download CSV file
        const blob = new Blob([data.data], { type: 'text/csv' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = data.filename;
        a.click();
        window.URL.revokeObjectURL(url);
        
        toast.success(`📥 Downloaded ${data.count} transactions!`);
      } else {
        toast.error('❌ No transactions to download');
      }
    } catch (error) {
      toast.error('❌ Failed to download transactions');
    }
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        labels: { color: '#ffffff' }
      }
    },
    scales: {
      x: {
        ticks: { color: '#ffffff' },
        grid: { color: 'rgba(255, 255, 255, 0.1)' }
      },
      y: {
        ticks: { color: '#ffffff' },
        grid: { color: 'rgba(255, 255, 255, 0.1)' }
      }
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.5 }}
      className="space-y-6"
    >
      {/* Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <MetricCard
          title="Total Transactions"
          value={metrics.total_transactions.toLocaleString()}
          icon={<Activity className="w-6 h-6" />}
          color="text-quantum-primary"
          trend={2.5}
        />
        <MetricCard
          title="Fraud Detected"
          value={metrics.fraud_detected}
          icon={<AlertTriangle className="w-6 h-6" />}
          color="text-quantum-accent"
          trend={-1.2}
        />
        <MetricCard
          title="Quantum Accuracy"
          value={`${(metrics.quantum_accuracy * 100).toFixed(1)}%`}
          icon={<Shield className="w-6 h-6" />}
          color="text-quantum-secondary"
          trend={0.8}
        />
        <MetricCard
          title="Avg Processing Time"
          value={`${(metrics.processing_time_avg * 1000).toFixed(1)}ms`}
          icon={<Clock className="w-6 h-6" />}
          color="text-yellow-400"
          trend={-0.5}
        />
      </div>

      {/* Charts and Quantum State */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 glass-card p-6">
          <h3 className="text-lg font-semibold mb-4 flex items-center">
            <TrendingUp className="w-5 h-5 mr-2 text-quantum-primary" />
            Real-Time Performance
          </h3>
          <div className="h-64">
            <Line data={chartData} options={chartOptions} />
          </div>
        </div>
        
        <QubitVisualization circuitState={circuitState} />
      </div>

             {/* Transaction Control */}
       <div className="glass-card p-6">
         <h3 className="text-lg font-semibold mb-4 flex items-center">
           <Zap className="w-5 h-5 mr-2 text-quantum-primary" />
           Transaction Control
         </h3>
         
         <div className="flex items-center justify-between mb-4">
           <div className="flex items-center space-x-4">
             <span className="text-gray-400">Status:</span>
             <span className={`px-3 py-1 rounded-full text-sm font-bold ${
               transactionControl.isGenerating 
                 ? 'bg-green-500 text-black' 
                 : 'bg-gray-500 text-white'
             }`}>
               {transactionControl.isGenerating ? '🟢 GENERATING' : '⚫ STOPPED'}
             </span>
           </div>
           
           <div className="flex space-x-3">
             <button
               onClick={startTransactionGeneration}
               disabled={transactionControl.isGenerating}
               className={`flex items-center px-4 py-2 rounded-lg font-semibold transition-all ${
                 transactionControl.isGenerating
                   ? 'bg-gray-600 text-gray-400 cursor-not-allowed'
                   : 'bg-green-500 text-black hover:bg-green-400 hover:scale-105'
               }`}
             >
               <Play className="w-4 h-4 mr-2" />
               Start
             </button>
             
             <button
               onClick={stopTransactionGeneration}
               disabled={!transactionControl.isGenerating}
               className={`flex items-center px-4 py-2 rounded-lg font-semibold transition-all ${
                 !transactionControl.isGenerating
                   ? 'bg-gray-600 text-gray-400 cursor-not-allowed'
                   : 'bg-red-500 text-white hover:bg-red-400 hover:scale-105'
               }`}
             >
               <Square className="w-4 h-4 mr-2" />
               Stop
             </button>
             
             <button
               onClick={downloadTransactions}
               className="flex items-center px-4 py-2 rounded-lg font-semibold bg-quantum-secondary text-black hover:bg-quantum-accent hover:scale-105 transition-all"
             >
               <Download className="w-4 h-4 mr-2" />
               Download
             </button>
           </div>
         </div>
         
         <div className="text-sm text-gray-400">
           💡 Click Start to begin generating live transactions. Click Stop to pause. Download to get all processed transactions as CSV.
         </div>
       </div>

       {/* Live Transactions */}
       <div className="glass-card p-6">
         <h3 className="text-lg font-semibold mb-4 flex items-center">
           <Zap className="w-5 h-5 mr-2 text-quantum-primary" />
           Live Transactions
         </h3>
        <div className="max-h-96 overflow-y-auto">
          {transactions.length > 0 ? (
            transactions.slice(-10).reverse().map((tx, index) => (
              <TransactionItem key={tx.transaction_id} transaction={tx} />
            ))
          ) : (
            <div className="text-center text-gray-400 py-8">
              <Database className="w-12 h-12 mx-auto mb-4 opacity-50" />
              <p>No transactions yet. Start the backend to see live data.</p>
            </div>
          )}
        </div>
      </div>
    </motion.div>
  );
};

export default Dashboard;
