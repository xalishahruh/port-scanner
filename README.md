Multithreaded Port Scanner

A fast, lightweight Python-based port scanner that uses multithreading to scan multiple ports in parallel.
This tool is designed for cybersecurity students, penetration testers, and network admins to quickly identify open ports and services on a target machine.


📦 Installation

Clone this repository:

git clone https://github.com/your-username/port-scanner.git
cd port-scanner


Make sure you have Python 3 installed:

python --version

▶️ Usage

Run the scanner from the command line:

python portscanner.py <target> <start_port> <end_port>

Example:
python portscanner.py 192.168.1.1 1 1024


⚡Why Multithreading?

A single-threaded scanner checks ports one at a time → very slow.

A multithreaded scanner checks multiple ports at once → much faster.

Example:

Single-thread: ~100 seconds for 1000 ports

Multithread (100 threads): ~1–2 seconds for 1000 ports
