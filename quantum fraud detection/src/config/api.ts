// API Configuration for Quantum Fraud Detection System
// Handles both development and production environments

export const API_CONFIG = {
  // Development (local backend)
  development: {
    baseURL: 'http://localhost:5000',
    wsURL: 'ws://localhost:5000'
  },
  // Production (IBM Cloud backend)
  production: {
    baseURL: 'https://quantum-fraud-detection.us-south.cf.appdomain.cloud',
    wsURL: 'wss://quantum-fraud-detection.us-south.cf.appdomain.cloud'
  }
};

// Get current environment
const isProduction = process.env.NODE_ENV === 'production' || 
                     process.env.VITE_NODE_ENV === 'production' ||
                     window.location.hostname !== 'localhost';

const config = isProduction ? API_CONFIG.production : API_CONFIG.development;

export const API_BASE_URL = config.baseURL;
export const WS_URL = config.wsURL;

// API Endpoints
export const API_ENDPOINTS = {
  // Health check
  health: `${API_BASE_URL}/api/health`,
  
  // Fraud detection
  detect: `${API_BASE_URL}/api/detect`,
  
  // Dashboard data
  dashboard: `${API_BASE_URL}/api/dashboard`,
  
  // Performance metrics
  performance: `${API_BASE_URL}/api/performance`,
  
  // CSV analysis
  csvAnalyze: `${API_BASE_URL}/api/csv/analyze`,
  
  // User fraud detection
  userFraud: `${API_BASE_URL}/api/user-fraud-detection/generate`,
  
  // Transaction generation
  startGeneration: `${API_BASE_URL}/api/transactions/start`,
  stopGeneration: `${API_BASE_URL}/api/transactions/stop`,
  
  // Blockchain analysis
  blockchain: `${API_BASE_URL}/api/blockchain/analyze`
};

// WebSocket endpoints
export const WS_ENDPOINTS = {
  socket: `${WS_URL}/socket.io/?EIO=4&transport=websocket`,
  realtime: `${WS_URL}/socket.io/?EIO=4&transport=websocket`
};

// Environment info
export const ENV_INFO = {
  isProduction,
  isDevelopment: !isProduction,
  backendURL: API_BASE_URL,
  wsURL: WS_URL,
  environment: isProduction ? 'production' : 'development'
};

// Log configuration for debugging
if (!isProduction) {
  console.log('🔧 API Configuration:', {
    environment: ENV_INFO.environment,
    backendURL: API_BASE_URL,
    wsURL: WS_URL
  });
}



