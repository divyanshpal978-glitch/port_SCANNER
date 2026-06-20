import socket

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)  # 1 second timeout

        result = sock.connect_ex((host, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED")

        sock.close()

    except Exception as e:
        print(f"Error scanning port {port}: {e}")

host = input("Enter target host/IP: ")

start_port = int(input("Start port: "))
end_port = int(input("End port: "))

print(f"\nScanning {host}...\n")

for port in range(start_port, end_port + 1):
    scan_port(host, port)

print("\nScan complete.")