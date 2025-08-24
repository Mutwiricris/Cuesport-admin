# run.py - Proxy Server for Remote Algorithm API
import os
from flask import Flask
from routes import bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(bp)
    return app

if __name__ == '__main__':
    app = create_app()
    port = int(os.getenv('PORT', 5000))
    host = os.getenv('HOST', '0.0.0.0')
    
    print("🚀 Starting Tournament Algorithm Proxy Server...")
    print(f"📍 Local proxy running on: http://{host if host != '0.0.0.0' else 'localhost'}:{port}")
    print(f"📍 Local API Base URL: [server_url]/api/algorithm")
    print(f"🌐 Remote API: https://thomasngomono.pythonanywhere.com/api/algorithm")
    print(f"🧪 Test proxy: [server_url]/api/algorithm/test-connection")
    
    app.run(debug=False, host=host, port=port)