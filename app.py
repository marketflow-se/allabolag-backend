"""
Allabolag Backend Service

This service uses the allabolag Python package to fetch company data.
Run with: python app.py
"""

from flask import Flask, jsonify
from flask_cors import CORS
from allabolag import Company
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

@app.route('/company/<orgnr>', methods=['GET'])
def get_company(orgnr):
    """
    Fetch company data from allabolag.se
    
    Args:
        orgnr: Organization number (e.g., "5590712807" or "559071-2807")
    
    Returns:
        JSON with company data and raw_data
    """
    try:
        # Remove any dashes or spaces from orgnr
        orgnr_clean = orgnr.replace('-', '').replace(' ', '')
        
        print(f"Fetching company data for orgnr: {orgnr_clean}")
        
        # Fetch company data using allabolag package
        company = Company(orgnr_clean)
        
        print(f"Successfully fetched data for {orgnr_clean}")
        
        return jsonify({
            'data': company.data,
            'raw_data': company.raw_data
        }), 200
        
    except Exception as e:
        print(f"Error fetching company {orgnr}: {str(e)}")
        return jsonify({
            'error': 'Failed to fetch company data',
            'details': str(e)
        }), 500

@app.route('/company', methods=['POST'])
def get_company_post():
    """
    Alternative POST endpoint that accepts orgnr in request body
    """
    try:
        from flask import request
        data = request.get_json()
        orgnr = data.get('orgnr')
        
        if not orgnr:
            return jsonify({'error': 'orgnr is required'}), 400
        
        # Remove any dashes or spaces
        orgnr_clean = orgnr.replace('-', '').replace(' ', '')
        
        print(f"Fetching company data for orgnr: {orgnr_clean}")
        
        # Fetch company data
        company = Company(orgnr_clean)
        
        return jsonify({
            'data': company.data,
            'raw_data': company.raw_data
        }), 200
        
    except Exception as e:
        print(f"Error fetching company: {str(e)}")
        return jsonify({
            'error': 'Failed to fetch company data',
            'details': str(e)
        }), 500

if __name__ == '__main__':
    # Railway and other cloud platforms set PORT automatically
    port = int(os.environ.get('PORT', 6000))
    print(f"Starting server on port {port}")
    print(f"Health check: http://localhost:{port}/health")
    print(f"Example: http://localhost:{port}/company/5590712807")
    # Use debug=False for production (Railway)
    app.run(host='0.0.0.0', port=port, debug=os.environ.get('DEBUG', 'False').lower() == 'true')

