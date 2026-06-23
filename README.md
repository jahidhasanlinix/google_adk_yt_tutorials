# Google ADK Setup

## 1. Setup Virtual Environment

### For WSL/Linux (Ubuntu)
Run the following commands in your terminal to set up the environment and start the Google ADK application:

```bash
# Create virtual environment
python3 -m venv .gadk

# Activate virtual environment
source .gadk/bin/activate

# Install ADK
pip install google-adk

# Create project
adk create pm_agent

# Run the app
adk run pm_agent

# Start ADK web interface
adk web --port 8000
