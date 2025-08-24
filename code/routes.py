# routes.py - API Proxy for Remote Algorithm
from flask import Blueprint, request, jsonify
import requests
import traceback

# Create Blueprint
bp = Blueprint('algorithm', __name__, url_prefix='/api/algorithm')

# Remote API Configuration
REMOTE_API_BASE = 'https://thomasngomono.pythonanywhere.com/api/algorithm'

def proxy_request(endpoint: str):
    """Proxy HTTP request to remote algorithm API"""
    try:
        # Get request data
        data = request.json if request.is_json else {}
        
        # Forward request to remote API
        url = f"{REMOTE_API_BASE}/{endpoint}"
        print(f"🌐 Proxying request to: {url}")
        print(f"📤 Request data: {data}")
        
        response = requests.post(url, json=data, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        print(f"📥 Response: {result}")
        
        return jsonify(result)
        
    except requests.exceptions.RequestException as e:
        error_msg = f"API proxy error: {str(e)}"
        print(f"❌ {error_msg}")
        return jsonify({'success': False, 'error': error_msg}), 500
    except Exception as e:
        error_msg = f"Unexpected proxy error: {str(e)}"
        print(f"❌ {error_msg}")
        print(f"❌ Traceback: {traceback.format_exc()}")
        return jsonify({'success': False, 'error': error_msg}), 500

# =================== PROXY ENDPOINTS ===================

@bp.route('/initialize-tournament', methods=['POST'])
def api_initialize_tournament():
    """Proxy initialize tournament request"""
    return proxy_request('initialize-tournament')

@bp.route('/community/finalize-winners', methods=['POST'])
def api_finalize_community_winners():
    """Proxy finalize community winners request"""
    return proxy_request('community/finalize-winners')

@bp.route('/community/next-round', methods=['POST'])
def api_community_next_round():
    """Proxy community next round request"""
    return proxy_request('community/next-round')

@bp.route('/county/initialize', methods=['POST'])
def api_initialize_county():
    """Proxy initialize county request"""
    return proxy_request('county/initialize')

@bp.route('/county/next-round', methods=['POST'])
def api_county_next_round():
    """Proxy county next round request"""
    return proxy_request('county/next-round')

@bp.route('/regional/initialize', methods=['POST'])
def api_initialize_regional():
    """Proxy initialize regional request"""
    return proxy_request('regional/initialize')

@bp.route('/regional/next-round', methods=['POST'])
def api_regional_next_round():
    """Proxy regional next round request"""
    return proxy_request('regional/next-round')

@bp.route('/national/initialize', methods=['POST'])
def api_initialize_national():
    """Proxy initialize national request"""
    return proxy_request('national/initialize')

@bp.route('/national/next-round', methods=['POST'])
def api_national_next_round():
    """Proxy national next round request"""
    return proxy_request('national/next-round')

@bp.route('/tournament/positions', methods=['POST'])
def api_tournament_positions():
    """Proxy tournament positions request"""
    return proxy_request('tournament/positions')

@bp.route('/tournament/matches', methods=['POST'])
def api_tournament_matches():
    """Proxy tournament matches request"""
    return proxy_request('tournament/matches')

@bp.route('/finalize', methods=['POST'])
def api_finalize_tournament():
    """Proxy finalize tournament request"""
    return proxy_request('finalize')

@bp.route('/test-connection', methods=['GET'])
def test_connection():
    """Test connection to remote API"""
    try:
        response = requests.get(f"{REMOTE_API_BASE}/test-connection", timeout=10)
        response.raise_for_status()
        result = response.json()
        return jsonify({
            'success': True,
            'message': 'Connection to remote API successful',
            'remote_response': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Failed to connect to remote API: {str(e)}'
        }), 500

@bp.route('/')
def index():
    """API information endpoint"""
    return jsonify({
        'message': 'Tournament Algorithm API Proxy',
        'remote_api': REMOTE_API_BASE,
        'status': 'active'
    })