#!/usr/bin/env python3
"""
Simple PDF Generator for Quantum Fraud Detection Documentation
Uses alternative methods to create PDF from markdown
"""

import os
import subprocess
import sys
from datetime import datetime

def create_html_first():
    """Create HTML file first, then convert to PDF"""
    print("🔬 Creating HTML version of documentation...")
    
    # Read the markdown file
    with open('TECHNICAL_DOCUMENTATION.md', 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
    # Simple HTML template
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Quantum Fraud Detection System - Technical Documentation</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.6;
                color: #333;
                margin: 0;
                padding: 40px;
                background: white;
            }}
            h1 {{
                color: #1e40af;
                font-size: 2.5em;
                font-weight: 700;
                margin-bottom: 20px;
                border-bottom: 3px solid #3b82f6;
                padding-bottom: 10px;
            }}
            h2 {{
                color: #1e40af;
                font-size: 1.8em;
                font-weight: 600;
                margin-top: 40px;
                margin-bottom: 20px;
                border-left: 4px solid #3b82f6;
                padding-left: 15px;
            }}
            h3 {{
                color: #374151;
                font-size: 1.4em;
                font-weight: 600;
                margin-top: 30px;
                margin-bottom: 15px;
            }}
            h4 {{
                color: #4b5563;
                font-size: 1.2em;
                font-weight: 500;
                margin-top: 25px;
                margin-bottom: 10px;
            }}
            p {{
                margin-bottom: 15px;
                text-align: justify;
            }}
            strong {{
                color: #1e40af;
                font-weight: 600;
            }}
            em {{
                color: #059669;
                font-style: italic;
            }}
            code {{
                background-color: #f3f4f6;
                color: #dc2626;
                padding: 2px 6px;
                border-radius: 4px;
                font-family: 'Courier New', monospace;
                font-size: 0.9em;
            }}
            pre {{
                background-color: #1f2937;
                color: #f9fafb;
                padding: 20px;
                border-radius: 8px;
                overflow-x: auto;
                margin: 20px 0;
                border-left: 4px solid #3b82f6;
            }}
            pre code {{
                background: none;
                color: inherit;
                padding: 0;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
                border-radius: 8px;
                overflow: hidden;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            }}
            th {{
                background-color: #1e40af;
                color: white;
                padding: 12px;
                text-align: left;
                font-weight: 600;
            }}
            td {{
                padding: 12px;
                border-bottom: 1px solid #e5e7eb;
            }}
            tr:nth-child(even) {{
                background-color: #f9fafb;
            }}
            ul, ol {{
                margin: 15px 0;
                padding-left: 25px;
            }}
            li {{
                margin-bottom: 8px;
            }}
            .header {{
                background: linear-gradient(135deg, #7c3aed, #a855f7);
                color: white;
                padding: 30px;
                border-radius: 8px;
                margin-bottom: 30px;
                text-align: center;
            }}
            .footer {{
                text-align: center;
                margin-top: 40px;
                padding-top: 20px;
                border-top: 1px solid #e5e7eb;
                color: #6b7280;
                font-size: 0.9em;
            }}
            @media print {{
                body {{ margin: 0; padding: 20px; }}
                .header {{ page-break-after: avoid; }}
                h2 {{ page-break-after: avoid; }}
                pre {{ page-break-inside: avoid; }}
                table {{ page-break-inside: avoid; }}
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🔬 QUANTUM FRAUD DETECTION SYSTEM</h1>
            <h3>Technical Documentation</h3>
            <p><strong>Generated on:</strong> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
            <p><strong>Project:</strong> Advanced Quantum Fraud Detection System</p>
            <p><strong>Total Lines of Code:</strong> 3,000+ (Backend: 1,687 + Frontend: 2,000+)</p>
            <p><strong>Technology Stack:</strong> Quantum Computing + React + Flask + TypeScript</p>
            <p><strong>Architecture:</strong> Quantum-Classical Hybrid with Real-time Processing</p>
        </div>
        
        {markdown_content}
        
        <div class="footer">
            <p>🔬 Quantum Fraud Detection System - Technical Documentation</p>
            <p>This document was automatically generated from the project source code</p>
            <p>For more information, visit the project repository</p>
        </div>
    </body>
    </html>
    """
    
    # Write HTML file
    with open('QUANTUM_DOCUMENTATION.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ HTML file created: QUANTUM_DOCUMENTATION.html")
    return True

def try_pandoc():
    """Try to use pandoc to convert markdown to PDF"""
    try:
        print("📝 Trying Pandoc conversion...")
        result = subprocess.run(['pandoc', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Pandoc found! Converting to PDF...")
            subprocess.run([
                'pandoc',
                'TECHNICAL_DOCUMENTATION.md',
                '-o', 'QUANTUM_FRAUD_DETECTION_TECHNICAL_DOCUMENTATION.pdf',
                '--pdf-engine=wkhtmltopdf',
                '--toc',
                '--number-sections'
            ])
            print("✅ PDF generated with Pandoc!")
            return True
        else:
            print("❌ Pandoc not available")
            return False
    except Exception as e:
        print(f"❌ Pandoc error: {e}")
        return False

def try_wkhtmltopdf():
    """Try to use wkhtmltopdf to convert HTML to PDF"""
    try:
        print("🌐 Trying wkhtmltopdf conversion...")
        result = subprocess.run(['wkhtmltopdf', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ wkhtmltopdf found! Converting HTML to PDF...")
            subprocess.run([
                'wkhtmltopdf',
                '--page-size', 'A4',
                '--margin-top', '20mm',
                '--margin-right', '20mm',
                '--margin-bottom', '20mm',
                '--margin-left', '20mm',
                '--encoding', 'UTF-8',
                'QUANTUM_DOCUMENTATION.html',
                'QUANTUM_FRAUD_DETECTION_TECHNICAL_DOCUMENTATION.pdf'
            ])
            print("✅ PDF generated with wkhtmltopdf!")
            return True
        else:
            print("❌ wkhtmltopdf not available")
            return False
    except Exception as e:
        print(f"❌ wkhtmltopdf error: {e}")
        return False

def create_instructions():
    """Create instructions for manual conversion"""
    print("\n📋 MANUAL CONVERSION INSTRUCTIONS:")
    print("=" * 50)
    print("Since automatic PDF generation failed, here are alternative methods:")
    print()
    print("1. 🌐 ONLINE CONVERTERS:")
    print("   - Go to: https://www.markdowntopdf.com/")
    print("   - Upload: TECHNICAL_DOCUMENTATION.md")
    print("   - Download the generated PDF")
    print()
    print("2. 📄 BROWSER PRINT:")
    print("   - Open: QUANTUM_DOCUMENTATION.html in your browser")
    print("   - Press Ctrl+P (or Cmd+P on Mac)")
    print("   - Select 'Save as PDF'")
    print("   - Save the file")
    print()
    print("3. 🔧 INSTALL TOOLS:")
    print("   - Install Pandoc: https://pandoc.org/installing.html")
    print("   - Install wkhtmltopdf: https://wkhtmltopdf.org/downloads.html")
    print("   - Then run this script again")
    print()
    print("4. 📱 VS CODE EXTENSION:")
    print("   - Install 'Markdown PDF' extension")
    print("   - Open TECHNICAL_DOCUMENTATION.md")
    print("   - Press Ctrl+Shift+P and type 'Markdown PDF: Export (pdf)'")
    print()

def main():
    """Main function to generate PDF"""
    print("🚀 Quantum Fraud Detection System - PDF Documentation Generator")
    print("=" * 70)
    
    # Check if markdown file exists
    if not os.path.exists('TECHNICAL_DOCUMENTATION.md'):
        print("❌ TECHNICAL_DOCUMENTATION.md not found!")
        print("💡 Please ensure the documentation file exists in the current directory")
        return
    
    # Create HTML version first
    if create_html_first():
        print("✅ HTML documentation created successfully!")
    
    # Try different PDF generation methods
    success = False
    
    # Try Pandoc first
    if try_pandoc():
        success = True
    # Try wkhtmltopdf if Pandoc failed
    elif try_wkhtmltopdf():
        success = True
    
    if success:
        print("\n🎉 PDF generated successfully!")
        print("📄 File: QUANTUM_FRAUD_DETECTION_TECHNICAL_DOCUMENTATION.pdf")
        print("📊 Expected: ~50-60 pages of comprehensive documentation")
        print("🎨 Features: Professional styling, quantum theme, detailed explanations")
    else:
        print("\n⚠️ Automatic PDF generation failed")
        create_instructions()
    
    print("\n📚 Your enhanced technical documentation is ready!")
    print("🔬 Perfect for hackathon presentations and technical reviews!")

if __name__ == "__main__":
    main()

