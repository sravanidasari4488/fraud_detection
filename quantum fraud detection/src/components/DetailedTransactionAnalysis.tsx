import React from 'react';
import { TrendingUp, TrendingDown, AlertTriangle, DollarSign, Clock, Globe, Bitcoin, Zap } from 'lucide-react';

interface DetailedTransactionAnalysisProps {
  data: any;
}

const DetailedTransactionAnalysis: React.FC<DetailedTransactionAnalysisProps> = ({ data }) => {
  if (!data || !data.detailed_transaction_analysis) {
    return null;
  }

  const analysis = data.detailed_transaction_analysis;

  const getFraudLevelColor = (level: string) => {
    switch (level) {
      case 'EXTREME_FRAUD':
        return 'text-red-400 bg-red-500/20';
      case 'HIGH_FRAUD':
        return 'text-orange-400 bg-orange-500/20';
      case 'MODERATE_FRAUD':
        return 'text-yellow-400 bg-yellow-500/20';
      default:
        return 'text-gray-400 bg-gray-500/20';
    }
  };

  const getFraudLevelIcon = (level: string) => {
    switch (level) {
      case 'EXTREME_FRAUD':
        return <AlertTriangle className="w-4 h-4" />;
      case 'HIGH_FRAUD':
        return <TrendingUp className="w-4 h-4" />;
      case 'MODERATE_FRAUD':
        return <TrendingDown className="w-4 h-4" />;
      default:
        return <AlertTriangle className="w-4 h-4" />;
    }
  };

  return (
    <div className="space-y-6">
      {/* Overall Statistics */}
      <div className="glass-card p-6">
        <h3 className="text-lg font-semibold mb-4 flex items-center">
          <TrendingUp className="w-5 h-5 mr-2 text-quantum-primary" />
          Overall Transaction Statistics
        </h3>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="text-center">
            <div className="text-2xl font-bold text-quantum-primary">
              {analysis.overall_statistics.total_transactions}
            </div>
            <div className="text-sm text-gray-400">Total Transactions</div>
          </div>
          <div className="text-center">
            <div className="text-2xl font-bold text-red-400">
              {analysis.overall_statistics.total_fraud_transactions}
            </div>
            <div className="text-sm text-gray-400">Fraud Transactions</div>
          </div>
          <div className="text-center">
            <div className="text-2xl font-bold text-yellow-400">
              {analysis.overall_statistics.total_suspicious_transactions}
            </div>
            <div className="text-sm text-gray-400">Suspicious Transactions</div>
          </div>
          <div className="text-center">
            <div className="text-2xl font-bold text-quantum-primary">
              {analysis.overall_statistics.overall_fraud_rate.toFixed(1)}%
            </div>
            <div className="text-sm text-gray-400">Overall Fraud Rate</div>
          </div>
        </div>
      </div>

      {/* Top Users by Fraud Count */}
      <div className="glass-card p-6">
        <h3 className="text-lg font-semibold mb-4 flex items-center">
          <AlertTriangle className="w-5 h-5 mr-2 text-quantum-primary" />
          Top Users by Fraud Transaction Count
        </h3>
        <div className="space-y-4">
          {analysis.top_users_by_fraud_count.map((user: any, index: number) => (
            <div key={user.user_name} className="border border-gray-700 rounded-lg p-4">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center space-x-3">
                  <div className="text-lg font-bold text-white">#{index + 1}</div>
                  <div>
                    <div className="text-lg font-semibold text-white">{user.user_name}</div>
                    <div className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-semibold ${getFraudLevelColor(user.fraud_level)}`}>
                      {getFraudLevelIcon(user.fraud_level)}
                      <span className="ml-1">{user.fraud_level.replace('_', ' ')}</span>
                    </div>
                  </div>
                </div>
                <div className="text-right">
                  <div className="text-2xl font-bold text-red-400">{user.fraud_transactions}</div>
                  <div className="text-sm text-gray-400">Fraud Transactions</div>
                </div>
              </div>

              {/* Transaction Breakdown */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                <div className="text-center">
                  <div className="text-lg font-semibold text-white">{user.total_transactions}</div>
                  <div className="text-xs text-gray-400">Total</div>
                </div>
                <div className="text-center">
                  <div className="text-lg font-semibold text-red-400">{user.fraud_transactions}</div>
                  <div className="text-xs text-gray-400">Fraud ({user.fraud_rate_percentage.toFixed(1)}%)</div>
                </div>
                <div className="text-center">
                  <div className="text-lg font-semibold text-yellow-400">{user.suspicious_transactions}</div>
                  <div className="text-xs text-gray-400">Suspicious ({user.suspicious_rate_percentage.toFixed(1)}%)</div>
                </div>
                <div className="text-center">
                  <div className="text-lg font-semibold text-green-400">{user.normal_transactions}</div>
                  <div className="text-xs text-gray-400">Normal ({user.normal_rate_percentage.toFixed(1)}%)</div>
                </div>
              </div>

              {/* Amount Analysis */}
              <div className="grid grid-cols-2 md:grid-cols-3 gap-4 mb-4">
                <div className="text-center">
                  <div className="text-lg font-semibold text-white">₹{user.total_amount.toLocaleString('en-IN')}</div>
                  <div className="text-xs text-gray-400">Total Amount</div>
                </div>
                <div className="text-center">
                  <div className="text-lg font-semibold text-red-400">₹{user.fraud_amount.toLocaleString('en-IN')}</div>
                  <div className="text-xs text-gray-400">Fraud Amount ({user.fraud_amount_percentage.toFixed(1)}%)</div>
                </div>
                <div className="text-center">
                  <div className="text-lg font-semibold text-quantum-primary">₹{user.average_transaction.toLocaleString('en-IN')}</div>
                  <div className="text-xs text-gray-400">Avg Transaction</div>
                </div>
              </div>

              {/* Fraud Patterns */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                <div className="text-center">
                  <div className="flex items-center justify-center mb-1">
                    <Globe className="w-4 h-4 text-blue-400 mr-1" />
                    <span className="text-lg font-semibold text-blue-400">{user.fraud_patterns.offshore}</span>
                  </div>
                  <div className="text-xs text-gray-400">Offshore</div>
                </div>
                <div className="text-center">
                  <div className="flex items-center justify-center mb-1">
                    <Bitcoin className="w-4 h-4 text-orange-400 mr-1" />
                    <span className="text-lg font-semibold text-orange-400">{user.fraud_patterns.crypto}</span>
                  </div>
                  <div className="text-xs text-gray-400">Crypto/Gambling</div>
                </div>
                <div className="text-center">
                  <div className="flex items-center justify-center mb-1">
                    <Clock className="w-4 h-4 text-purple-400 mr-1" />
                    <span className="text-lg font-semibold text-purple-400">{user.fraud_patterns.late_night}</span>
                  </div>
                  <div className="text-xs text-gray-400">Late Night</div>
                </div>
                <div className="text-center">
                  <div className="flex items-center justify-center mb-1">
                    <DollarSign className="w-4 h-4 text-green-400 mr-1" />
                    <span className="text-lg font-semibold text-green-400">{user.fraud_patterns.high_amount}</span>
                  </div>
                  <div className="text-xs text-gray-400">High Amount</div>
                </div>
              </div>

              {/* Quantum Analysis */}
              <div className="mb-4">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-sm text-gray-400">Quantum Score</span>
                  <span className="text-sm font-semibold text-quantum-primary">
                    {(user.avg_quantum_score * 100).toFixed(1)}%
                  </span>
                </div>
                <div className="w-full bg-gray-700 rounded-full h-2">
                  <div 
                    className="bg-quantum-primary h-2 rounded-full transition-all duration-300"
                    style={{ width: `${user.avg_quantum_score * 100}%` }}
                  ></div>
                </div>
              </div>

              {/* Fraud Reasons */}
              <div className="mb-4">
                <h4 className="text-sm font-semibold text-gray-300 mb-2">Why This User Has More Fraud:</h4>
                <div className="space-y-1">
                  {user.fraud_reasons.map((reason: string, idx: number) => (
                    <div key={idx} className="text-xs text-yellow-400 flex items-start">
                      <span className="mr-2">•</span>
                      <span>{reason}</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Sample Transaction IDs */}
              {user.sample_fraud_transaction_ids.length > 0 && (
                <div>
                  <h4 className="text-sm font-semibold text-gray-300 mb-2">Sample Fraud Transaction IDs:</h4>
                  <div className="flex flex-wrap gap-2">
                    {user.sample_fraud_transaction_ids.map((txId: string, idx: number) => (
                      <span key={idx} className="text-xs bg-red-500/20 text-red-400 px-2 py-1 rounded">
                        {txId}
                      </span>
                    ))}
                    {user.total_fraud_transaction_ids > 5 && (
                      <span className="text-xs text-gray-400 px-2 py-1">
                        ... and {user.total_fraud_transaction_ids - 5} more
                      </span>
                    )}
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default DetailedTransactionAnalysis;
