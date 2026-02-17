import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Activity, 
  BarChart3, 
  FileText, 
  Settings, 
  Zap,
  Atom,
  Shield,
  TrendingUp,
  Users
} from 'lucide-react';
import Dashboard from './components/Dashboard';
import TestTransaction from './components/TestTransaction';
import HighAccuracyCSVUpload from './components/HighAccuracyCSVUpload';
import UserFraudDetection from './components/UserFraudDetection';
import HackathonLevelFraudDetection from './components/HackathonLevelFraudDetection';
import SettingsPanel from './components/SettingsPanel';

const TabButton: React.FC<{
  to: string;
  icon: React.ReactNode;
  label: string;
  isActive: boolean;
}> = ({ to, icon, label, isActive }) => (
  <Link to={to}>
    <motion.div
      className={`flex items-center space-x-2 px-4 py-3 rounded-lg transition-all duration-200 ${
        isActive 
          ? 'bg-quantum-primary/20 text-quantum-primary border border-quantum-primary/30' 
          : 'text-gray-300 hover:text-white hover:bg-white/5'
      }`}
      whileHover={{ scale: 1.02 }}
      whileTap={{ scale: 0.98 }}
    >
      {icon}
      <span className="font-medium">{label}</span>
    </motion.div>
  </Link>
);

const AppContent: React.FC = () => {
  const location = useLocation();
  
  const tabs = [
    { path: '/', icon: <Activity size={20} />, label: 'Dashboard' },
    { path: '/test', icon: <Zap size={20} />, label: 'Test Transaction' },
    { path: '/csv', icon: <FileText size={20} />, label: 'CSV Upload' },
    { path: '/user-fraud', icon: <Users size={20} />, label: 'User Fraud Detection' },
    { path: '/settings', icon: <Settings size={20} />, label: 'Settings' },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-quantum-dark via-quantum-darker to-quantum-darkest">
      {/* Header */}
      <header className="glass-card border-b border-white/20 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-4">
              <div className="flex items-center space-x-2">
                <Atom className="w-8 h-8 text-quantum-primary animate-spin-slow" />
                <h1 className="text-2xl font-bold quantum-text-gradient">
                  Quantum Fraud Detection
                </h1>
              </div>
              <div className="hidden md:flex items-center space-x-2 text-sm text-gray-300">
                <div className="status-indicator status-online"></div>
                <span>System Online</span>
              </div>
            </div>
            
            <div className="flex items-center space-x-4">
              <div className="hidden md:flex items-center space-x-2 text-sm">
                <Shield className="w-4 h-4 text-quantum-secondary" />
                <span>95.8% Accuracy</span>
              </div>
              <div className="hidden md:flex items-center space-x-2 text-sm">
                <TrendingUp className="w-4 h-4 text-quantum-accent" />
                <span>1M+ TPS</span>
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Navigation Tabs */}
      <nav className="glass-card border-b border-white/20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex space-x-1 py-2">
            {tabs.map((tab) => (
              <TabButton
                key={tab.path}
                to={tab.path}
                icon={tab.icon}
                label={tab.label}
                isActive={location.pathname === tab.path}
              />
            ))}
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <AnimatePresence mode="wait">
          <Routes location={location} key={location.pathname}>
            <Route path="/" element={<Dashboard />} />
            <Route path="/test" element={<TestTransaction />} />
            <Route path="/csv" element={<HighAccuracyCSVUpload />} />
            <Route path="/user-fraud" element={<HackathonLevelFraudDetection />} />
            <Route path="/settings" element={<SettingsPanel />} />
          </Routes>
        </AnimatePresence>
      </main>
    </div>
  );
};

const App: React.FC = () => {
  return (
    <Router>
      <AppContent />
    </Router>
  );
};

export default App;
