from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    hostname = os.environ.get('HOSTNAME', 'local')
    return f"""
    <html>
        <head>
            <title>Kubernetes Lab App</title>
            <style>
                body {{ font-family: Arial, sans-serif; text-align: center; margin-top: 50px; }}
                h1 {{ color: #326ce5; }}
                .container {{ padding: 20px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Hello from Kubernetes!</h1>
                <p>This Flask app is running in a container.</p>
                <p><strong>Hostname:</strong> {hostname}</p>
            </div>
        </body>
    </html>
    """

@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
