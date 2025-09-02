import socket
import threading
import queue
import sys
import json
import random

from datetime import datetime

port_queue = queue.Queue()
open_ports = []

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        if result == 0:
            try:
                banner=sock.recv(1024).decode().strip()
            except:
                banner = "No banner"
            print(f"[+] Port {port} is open | Service: {banner}")
            open_ports.append((port, banner))
        sock.close()
    except Exception as e:
        pass

def worker(target):
    while not port_queue.empty():
        port = port_queue.get()
        scan_port(target, port)
        port_queue.task_done()

def save_results(filename):
    with open(filename, "w") as f:
        json.dump(open_ports, f, indent=4)
    print(f"\n[*] Results saved to {filename}")

# Main function
def main():
    if len(sys.argv) != 4:
        print("Usage: python portscanner.py <target> <start_port> <end_port>")
        sys.exit(1)

    target = sys.argv[1]
    start_port = int(sys.argv[2])
    end_port = int(sys.argv[3])
    num_threads = int(sys.argv[4]) if len(sys.argv) > 4 else 100
    output_file = sys.argv[5] if len(sys.argv) > 5 else None

    print(f"\n[***] Starting scan on {target}")
    print(f"[*] Time started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    print(f"[*] Using {num_threads} threads\n")

    # Fill the queue with ports
    for port in range(start_port, end_port + 1):
        port_queue.put(port)

    # Start multithreading
    thread_list = []
    for _ in range(100):  # Number of threads
        t = threading.Thread(target=worker, args=(target,))
        t.daemon = True
        t.start()
        thread_list.append(t)

    # Wait until queue is empty
    port_queue.join()

    print("\n[***] Scan complete!")
    print(f"[*] Open ports on {target}: {open_ports}")

    if output_file:
        save_results(output_file)




if __name__ == "__main__":
    main()