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

def generate_big_log(filename="big_server.log", total_lines=100000):
    print(f"Generating {total_lines} lines...")
    with open(filename, "w") as file:
        for i in range(total_lines):
            if random.random() < 0.05:
                file.write("MALFORMED LINE\n")
            else:
                file.write(generate_log_line())
    print("Done.")

if __name__ == "__main__":
    lines = int(input("How many lines? (e.g. 100000): "))
    generate_big_log(total_lines=lines)

