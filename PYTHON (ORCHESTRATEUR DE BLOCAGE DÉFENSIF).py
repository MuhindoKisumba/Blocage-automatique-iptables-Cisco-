import psycopg2
import subprocess
import time
from datetime import datetime, timedelta

DB_CONFIG = {
    "host": "localhost",
    "database": "logistique",
    "user": "postgres",
    "password": "1234"
}

BLOCK_DURATION = 1800

WHITELIST = [
    "127.0.0.1",
    "192.168.1.1"
]

blocked_ips = {}

def db():
    return psycopg2.connect(**DB_CONFIG)

def block_ip_linux(ip):
    if ip in WHITELIST:
        return

    subprocess.run([
        "iptables",
        "-A",
        "INPUT",
        "-s",
        ip,
        "-j",
        "DROP"
    ])

    blocked_ips[ip] = datetime.now() + timedelta(seconds=BLOCK_DURATION)

def unblock_ip_linux(ip):
    subprocess.run([
        "iptables",
        "-D",
        "INPUT",
        "-s",
        ip,
        "-j",
        "DROP"
    ])

def process():
    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT action
        FROM logistique.audit_logs
        WHERE action LIKE '%SUSPICIOUS LOGIN%'
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cur.fetchall()

    for row in rows:
        action = row[0]

        if "IP:" in action:
            ip = action.split("IP:")[1].split("|")[0].strip()

            if ip not in blocked_ips:
                block_ip_linux(ip)

def cleanup():
    now = datetime.now()

    expired = [
        ip for ip, expiry in blocked_ips.items()
        if now > expiry
    ]

    for ip in expired:
        unblock_ip_linux(ip)
        del blocked_ips[ip]

while True:
    process()
    cleanup()
    time.sleep(30)
