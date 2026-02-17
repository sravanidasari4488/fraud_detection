export interface Transaction {
  transaction_id: string;
  timestamp: string;
  amount: number;
  location: string;
  merchant: string;
  fraud_status: 'NORMAL' | 'SUSPICIOUS' | 'HIGH_RISK' | 'FRAUD';
  quantum_score: number;
  processing_time?: number;
}

export interface PerformanceMetrics {
  total_transactions: number;
  fraud_detected: number;
  quantum_accuracy: number;
  processing_time_avg: number;
  fraud_rate: number;
  blockchain_transactions: number;
  error_rate?: number;
}

export interface QuantumCircuitState {
  circuit_depth: number;
  entanglement_measure: number;
  coherence_time: number;
  error_rate: number;
}

export interface DashboardData {
  performance_metrics: PerformanceMetrics;
  quantum_circuit_state: QuantumCircuitState;
  live_transactions: Transaction[];
  recent_alerts: any[];
}

export interface TestTransaction {
  amount: number;
  location: string;
  merchant: string;
  user_age: number;
  hour: number;
  transaction_type: string;
}

export interface TestResult {
  fraud_status: string;
  quantum_score: number;
  final_score: number;
  processing_time: number;
  confidence: number;
  quantum_metadata?: any;
  blockchain_analysis?: any;
}

export interface CSVData {
  headers: string[];
  rows: any[];
  filename: string;
}

export interface ChartDataPoint {
  time: string;
  fraud_rate: number;
  processing_time: number;
}


