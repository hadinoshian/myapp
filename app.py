from flask import Flask
import psutil
import redis

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379)

@app.route('/')
def index():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    count = r.incr('visits')
    return f"""
    <h1>Server Monitor</h1>
    <p>CPU: {cpu}%</p>
    <p>RAM: {ram}%</p>
    <p>بازدید: {count} بار</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
