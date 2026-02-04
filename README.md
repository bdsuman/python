# FastAPI Lab 1 - Quick Start

## System Setup

Update packages and install Python venv support:

```
sudo apt update
sudo apt install python3.12-venv -y
```

Set Python alias and reload shell:

```
alias python=python3.12
source ~/.bashrc
```

## Project Files

Create the initial files:

```
touch main.py .env requirements.txt
```

Add environment variables in .env:

```
//in env
APP_NAME=FastAPI Lab 1
ENVIRONMENT=development
```

## Virtual Environment

Create the virtual environment:

```
# Create virtual environment
python -m venv .venv
```

Activate it:

```
# Activate it
source .venv/bin/activate
```

## Dependencies

Add these to requirements.txt:

```
# Write on required.txt file
fastapi==0.115.5
uvicorn[standard]==0.32.0
python-dotenv==1.0.1
```

Install dependencies:

Step 5: Install Dependencies

```
pip install -r requirements.txt
```

## Application

Step 6: Write Your FastAPI Application

Create main.py with the following code:

Find the wt0 IP address for the Poridhi's VM currently you are running by using the command:

```
ifconfig
```

## Run the Server

Run Your Server

#Start the development server with auto-reload:

```
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```