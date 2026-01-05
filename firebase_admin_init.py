import firebase_admin
from firebase_admin import credentials, firestore
import os

# Path to your Firebase service account key JSON file
FIREBASE_KEY_PATH = os.getenv('FIREBASE_KEY_PATH', 'firebase_service_account.json')

# Global flag to track if Firebase is available
firebase_available = False
db = None

try:
    if os.path.exists(FIREBASE_KEY_PATH):
        if not firebase_admin._apps:
            cred = credentials.Certificate(FIREBASE_KEY_PATH)
            firebase_admin.initialize_app(cred)
        
        db = firestore.client()
        firebase_available = True
        print("✅ Firebase initialized successfully")
    else:
        print(f"⚠️ Firebase credentials not found at {FIREBASE_KEY_PATH}")
        print("   Firestore features disabled - using local JSON storage only")
except Exception as e:
    print(f"⚠️ Firebase initialization failed: {e}")
    print("   Firestore features disabled - using local JSON storage only")
    firebase_available = False
    db = None
