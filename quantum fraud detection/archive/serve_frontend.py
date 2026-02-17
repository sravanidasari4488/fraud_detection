#!/usr/bin/env python3
"""
🏆 Frontend Server for Quantum Fraud Detection Dashboard
Simple HTTP server to serve the beautiful frontend
"""

import http.server
import socketserver
import webbrowser
import os
import threading
import time
from pathlib import Path

class QuantumDashboardServer:
    def __init__(self, port=8080):
        self.port = port
        self.server = None
        
    def start_server(self):
        """Start the HTTP server"""
        try:
            # Change to the directory containing the HTML file
            os.chdir(Path(__file__).parent)
            
            # Create server
            handler = http.server.SimpleHTTPRequestHandler
            self.server = socketserver.TCPServer(("", self.port), handler)
            
            print(f"🚀 Starting Quantum Dashboard Server...")
            print(f"📡 Server running on http://localhost:{self.port}")
            print(f"🌐 Dashboard available at http://localhost:{self.port}/quantum_dashboard.html")
            print(f"🔗 Press Ctrl+C to stop the server")
            print("=" * 60)
            
            # Start server in a separate thread
            server_thread = threading.Thread(target=self.server.serve_forever)
            server_thread.daemon = True
            server_thread.start()
            
            # Open browser after a short delay
            time.sleep(2)
            webbrowser.open(f"http://localhost:{self.port}/quantum_dashboard.html")
            
            # Keep main thread alive
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n🛑 Stopping server...")
                self.stop_server()
                
        except Exception as e:
            print(f"❌ Error starting server: {e}")
    
    def stop_server(self):
        """Stop the HTTP server"""
        if self.server:
            self.server.shutdown()
            self.server.server_close()
            print("✅ Server stopped")

def main():
    """Main function to start the frontend server"""
    print("🏆 QUANTUM FRAUD DETECTION DASHBOARD")
    print("=" * 60)
    print("🎨 Beautiful Frontend Dashboard")
    print("📊 Real-time Metrics & Charts")
    print("🔬 Interactive Quantum Circuit Visualization")
    print("⚡ Live Transaction Monitoring")
    print("🧪 Test Transaction Interface")
    print("=" * 60)
    
    # Check if the HTML file exists
    if not os.path.exists("quantum_dashboard.html"):
        print("❌ quantum_dashboard.html not found!")
        print("Make sure the file is in the same directory as this script.")
        return
    
    # Start server
    server = QuantumDashboardServer(port=8080)
    server.start_server()

if __name__ == "__main__":
    main()
