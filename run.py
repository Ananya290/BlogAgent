import os
import sys
from pathlib import Path

# Ensure the project root is on sys.path for package imports.
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from app.frontend.streamlit_app import main


if __name__ == "__main__":
    # Run the Streamlit app from the project root so relative imports resolve.
    os.chdir(ROOT)
    os.system("streamlit run app/frontend/streamlit_app.py")
