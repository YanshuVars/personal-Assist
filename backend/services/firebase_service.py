"""
Firebase Admin SDK initialization for backend.
Provides Firestore client and Auth verification.
"""
import firebase_admin
from firebase_admin import credentials, firestore, auth, storage
import os

# Initialize Firebase Admin
_cred_path = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH", "../rammedicfriend-firebase-adminsdk-fbsvc-2a98a7dcd9.json")
_cred = credentials.Certificate(_cred_path)
_app = firebase_admin.initialize_app(_cred, {
    "storageBucket": "rammedicfriend.firebasestorage.app"
})

# Firestore client
db = firestore.client()

# Storage bucket
bucket = storage.bucket()


def verify_token(id_token: str) -> dict:
    """
    Verify a Firebase ID token from the frontend.
    Returns the decoded token with uid, email, etc.
    Raises firebase_admin.auth.InvalidIdTokenError if invalid.
    """
    decoded = auth.verify_id_token(id_token)
    return decoded


def get_user_id(id_token: str) -> str:
    """Extract user_id (uid) from a Firebase ID token."""
    decoded = verify_token(id_token)
    return decoded["uid"]
