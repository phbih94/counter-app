import time
from flask import Flask
from redis import Redis

app = Flask(__name__)
# Kết nối tới con database tên là "redis-db" (tên này lát nữa đặt trong Docker)
cache = Redis(host='redis-db', port=6379)

def get_hit_count():
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except Exception as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)

@app.route('/')
def hello():
    count = get_hit_count()
    return f'''
    <html>
        <head><title>Test Counter</title></head>
        <body style="background:#0a0e17; color:#fff; text-align:center; font-family:sans-serif; padding-top:100px;">
            <h1 style="color:#00ffcc; font-size:45px;">HỆ THỐNG GIÁM SÁT TRUY CẬP</h1>
            <p style="font-size:24px;">Chào Bình! Trang web này đã được ghé thăm <span style="color:#ff0055; font-weight:bold; font-size:35px;">{count}</span> lần!</p>
            <p style="color:#4f5666;">Dữ liệu đang được lưu real-time vào Database Redis ngầm.</p>
        </body>
    </html>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
