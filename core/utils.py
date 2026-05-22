import datetime
import os

def print_banner():
    print("Zorvyn Lab Dashboard initialized")

def clear_terminal():
    os.system('clear' if os.name == 'posix' else 'cls')

def log_event(level, message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{level}] {timestamp} - {message}")
