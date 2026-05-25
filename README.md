# Blog Writer Agent

A starter structure for a blog generation application using a Streamlit frontend and a multi-node backend.

## Project structure

- `app/frontend/streamlit_app.py` - Streamlit UI entry point
- `app/backend/graph.py` - Top-level graph orchestration
- `app/backend/nodes/` - Node implementations for routing, research, workflow, and reduction
- `app/backend/services/` - Service wrappers for LLM, Tavily, and image generation
- `app/backend/utils/` - Shared helper utilities
- `images/` - Generated or source images
- `blogs/` - Output blog files
- `notebooks/` - Experiment notebooks
- `tests/` - Test cases

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python run.py
   ```
