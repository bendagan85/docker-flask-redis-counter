from flask import Flask, render_template
import redis

app = Flask(__name__)


redis_host = 'redis_container'  
redis_port = 6379               
redis_password = 'default'  


redis_conn = redis.StrictRedis(
    host=redis_host,
    port=redis_port,
    password=redis_password,
    decode_responses=True
)

redis_conn = redis.StrictRedis(
    host=redis_host,
    port=redis_port,
    decode_responses=True
)


page_counter_key = 'page_counter'


@app.route('/')
def index():
    page_count = redis_conn.incr(page_counter_key)
    return render_template('index.html', page_count=page_count)


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0")

