import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Settings, Cpu, Shield, Database, Zap, Save, RefreshCw } from 'lucide-react';

const SettingsPanel: React.FC = () => {
  const [settings, setSettings] = useState({
    quantumBackend: 'AerSimulator',
    qubits: 6,
    shots: 1024,
    errorCorrection: true,
    blockchainIntegration: true,
    ensembleMethods: true,
    realTimeUpdates: true,
    autoSave: true,
    notifications: true,
  });

  const [loading, setLoading] = useState(false);

  const handleSettingChange = (key: string, value: any) => {
    setSettings(prev => ({
      ...prev,
      [key]: value,
    }));
  };

  const saveSettings = async () => {
    setLoading(true);
    // Simulate saving settings
    await new Promise(resolve => setTimeout(resolve, 1000));
    setLoading(false);
  };

  const resetSettings = () => {
    setSettings({
      quantumBackend: 'AerSimulator',
      qubits: 6,
      shots: 1024,
      errorCorrection: true,
      blockchainIntegration: true,
      ensembleMethods: true,
      realTimeUpdates: true,
      autoSave: true,
      notifications: true,
    });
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
          <Settings className="w-6 h-6 mr-2 text-quantum-primary" />
          System Settings
        </h2>
        <p className="text-gray-400 mb-6">
          Configure your quantum fraud detection system parameters and preferences.
        </p>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Quantum Settings */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold flex items-center">
              <Cpu className="w-5 h-5 mr-2 text-quantum-primary" />
              Quantum Configuration
            </h3>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Quantum Backend
              </label>
              <select
                value={settings.quantumBackend}
                onChange={(e) => handleSettingChange('quantumBackend', e.target.value)}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:border-quantum-primary focus:ring-1 focus:ring-quantum-primary"
              >
                <option value="AerSimulator">AerSimulator (Local)</option>
                <option value="IBMQuantum">IBM Quantum</option>
                <option value="AWSBraket">AWS Braket</option>
                <option value="AzureQuantum">Azure Quantum</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Number of Qubits: {settings.qubits}
              </label>
              <input
                type="range"
                min="2"
                max="12"
                value={settings.qubits}
                onChange={(e) => handleSettingChange('qubits', parseInt(e.target.value))}
                className="w-full h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Shots: {settings.shots}
              </label>
              <input
                type="range"
                min="100"
                max="4096"
                step="100"
                value={settings.shots}
                onChange={(e) => handleSettingChange('shots', parseInt(e.target.value))}
                className="w-full h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
              />
            </div>

            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-300">Error Correction</span>
              <button
                onClick={() => handleSettingChange('errorCorrection', !settings.errorCorrection)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  settings.errorCorrection ? 'bg-quantum-primary' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    settings.errorCorrection ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>

            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-300">Ensemble Methods</span>
              <button
                onClick={() => handleSettingChange('ensembleMethods', !settings.ensembleMethods)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  settings.ensembleMethods ? 'bg-quantum-primary' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    settings.ensembleMethods ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
          </div>

          {/* System Settings */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold flex items-center">
              <Shield className="w-5 h-5 mr-2 text-quantum-secondary" />
              System Configuration
            </h3>

            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-300">Blockchain Integration</span>
              <button
                onClick={() => handleSettingChange('blockchainIntegration', !settings.blockchainIntegration)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  settings.blockchainIntegration ? 'bg-quantum-primary' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    settings.blockchainIntegration ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>

            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-300">Real-time Updates</span>
              <button
                onClick={() => handleSettingChange('realTimeUpdates', !settings.realTimeUpdates)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  settings.realTimeUpdates ? 'bg-quantum-primary' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    settings.realTimeUpdates ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>

            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-300">Auto Save</span>
              <button
                onClick={() => handleSettingChange('autoSave', !settings.autoSave)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  settings.autoSave ? 'bg-quantum-primary' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    settings.autoSave ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>

            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-300">Notifications</span>
              <button
                onClick={() => handleSettingChange('notifications', !settings.notifications)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  settings.notifications ? 'bg-quantum-primary' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    settings.notifications ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
          </div>
        </div>

        {/* System Info */}
        <div className="mt-8 p-4 bg-white/5 rounded-lg">
          <h3 className="text-lg font-semibold mb-4 flex items-center">
            <Database className="w-5 h-5 mr-2 text-quantum-accent" />
            System Information
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
            <div className="flex justify-between">
              <span className="text-gray-400">System Version:</span>
              <span className="font-semibold">v2.1.0</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-400">Quantum Backend:</span>
              <span className="font-semibold">{settings.quantumBackend}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-400">Qiskit Version:</span>
              <span className="font-semibold">0.44.0</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-400">Last Updated:</span>
              <span className="font-semibold">{new Date().toLocaleDateString()}</span>
            </div>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="mt-6 flex flex-col sm:flex-row gap-4">
          <motion.button
            onClick={saveSettings}
            disabled={loading}
            className="flex-1 quantum-gradient text-black font-bold py-3 px-6 rounded-lg hover:shadow-lg transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
          >
            {loading ? (
              <div className="flex items-center justify-center">
                <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-black mr-2"></div>
                Saving...
              </div>
            ) : (
              <div className="flex items-center justify-center">
                <Save className="w-4 h-4 mr-2" />
                Save Settings
              </div>
            )}
          </motion.button>

          <motion.button
            onClick={resetSettings}
            className="flex-1 bg-gray-600 text-white font-bold py-3 px-6 rounded-lg hover:bg-gray-700 transition-all duration-200"
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
          >
            <div className="flex items-center justify-center">
              <RefreshCw className="w-4 h-4 mr-2" />
              Reset to Defaults
            </div>
          </motion.button>
        </div>
      </div>
    </motion.div>
  );
};

export default SettingsPanel;


