import os
import sys
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename

try:
    from analyzer_core import analyze_log_file
except ImportError as e:
    print(f"Error importing analyzer_core: {e}")
    sys.exit(1)

app = Flask(__name__)
CORS(app)

# Configure for large file uploads
UPLOAD_FOLDER = "uploads"
MAX_CONTENT_LENGTH = 500 * 1024 * 1024  # 500 MB max
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return "Web Server Log Analyzer API is running 🚀"


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded", "total_requests": 0, "status_codes": {}, "errors": []}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "Empty filename", "total_requests": 0, "status_codes": {}, "errors": []}), 400

        # Secure filename
        filename = secure_filename(file.filename)
        if not filename:
            filename = "upload_temp.log"
        
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        print(f"\n[LOG] Uploading file: {filename}")
        print(f"[LOG] File size: {len(file.read())} bytes")
        file.seek(0)  # Reset file pointer
        file.save(filepath)
        print(f"[LOG] Saved to: {filepath}")
        print(f"[LOG] File size on disk: {os.path.getsize(filepath)} bytes")

        print(f"[LOG] Starting analysis...")
        result = analyze_log_file(filepath)
        print(f"[LOG] Analysis complete. Total requests: {result.get('total_requests', 0)}")
        
        # Clean up
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                print(f"[LOG] Cleaned up file: {filepath}")
        except Exception as cleanup_err:
            print(f"[WARN] Cleanup error: {cleanup_err}")
        
        return jsonify(result)
    
    except Exception as e:
        import traceback
        print(f"[ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"error": str(e), "total_requests": 0, "status_codes": {}, "errors": []}), 500


if __name__ == "__main__":
    print("=" * 60)
    print("Starting Flask Log Analyzer Server")
    print("=" * 60)
    print("Listening on: http://127.0.0.1:5000")
    print(f"Max upload size: 500 MB")
    print("=" * 60)
    sys.stdout.flush()
    # Use longer timeout for large file uploads
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False, threaded=True)


