import random
import time
from datetime import datetime

ips = ["127.0.0.1", "192.168.1.1", "203.0.113.195", "72.14.199.147", "54.241.32.108"]
methods = ["GET", "POST"]
endpoints = ["/home", "/login", "/products", "/contact", "/about"]
statuses = [200, 200, 200, 404, 500]

def generate_log_line():
    ip = random.choice(ips)
    method = random.choice(methods)
    endpoint = random.choice(endpoints)
    status = random.choice(statuses)
    size = random.randint(100, 5000)
    timestamp = datetime.now().strftime("%d/%b/%Y:%H:%M:%S")

    return f'{ip} - - [{timestamp} +0000] "{method} {endpoint} HTTP/1.1" {status} {size}\n'


def generate_logs():
    print("🚀 Log generator started...")
    while True:
        with open("server.log", "a") as file:
            # 10% chance to generate malformed log
            if random.random() < 0.1:
                file.write("MALFORMED LINE\n")
            else:
                file.write(generate_log_line())

        print("Generated log line")
        time.sleep(2)   # generate every 2 seconds


if __name__ == "__main__":
    generate_logs()
