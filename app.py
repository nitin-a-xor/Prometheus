from flask import Flask, Response
from prometheus_client import Counter, Gauge, generate_latest

app = Flask(__name__)

REQUEST_COUNT = Counter('app_requests_total', 'Total HTTP requests')
IN_PROGRESS = Gauge('app_requests_in_progress', 'In-progress requests')

@app.route('/')
def home():
    REQUEST_COUNT.inc()
    IN_PROGRESS.inc()
    import time; time.sleep(0.3)
    IN_PROGRESS.dec()
    return "Hello, Minikube!"

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype='text/plain')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
