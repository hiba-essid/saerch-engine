"""
Startup script that handles NumPy warnings and starts the server
"""
import warnings
import os

# Suppress NumPy warnings
warnings.filterwarnings('ignore', category=RuntimeWarning)
os.environ['PYTHONWARNINGS'] = 'ignore'

# Now import and run the main app
if __name__ == "__main__":
    import uvicorn
    from main import app
    
    print("=" * 60)
    print("🚀 Starting Intelligent Search Engine Server")
    print("=" * 60)
    print("📍 Server will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🌐 Frontend: http://localhost:3000")
    print("=" * 60)
    
    try:
        uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        print("\nIf you see NumPy errors, try:")
        print("  pip install --upgrade numpy torch sentence-transformers")
