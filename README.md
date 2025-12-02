# Kubernetes Lab Assignment 4

A simple Python Flask application for learning Kubernetes deployment.

## Project Structure

```
LabAssignment4/
├── app.py          # Flask application
├── Dockerfile      # Container configuration
├── requirements.txt # Python dependencies
└── README.md       # This file
```

## Local Development

### Run locally (without Docker):
```bash
pip install -r requirements.txt
python app.py
```

### Build and run with Docker:
```bash
docker build -t flask-k8s-app .
docker run -p 5000:5000 flask-k8s-app
```

Access the app at: http://localhost:5000

## Endpoints

- `/` - Main page with welcome message
- `/health` - Health check endpoint

## Kubernetes Deployment

Kubernetes manifests will be added in subsequent tasks.
