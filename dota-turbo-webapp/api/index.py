import os
import sys

# When deployed from this directory's Vercel project root, app.py is one level
# above api/. Keep this explicit so the Python runtime can import the app.
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app import app

