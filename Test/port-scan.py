import socket   #is labrary for connect network

target = input("Enter traget IP:")
start_port = int(input("Enter start port:"))
end_port = int(input("End Port:"))

print(f"\nScanning {target}..\n")

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   #AF_INET = ipv4, SOCK_STREAM = TCP protocol
    socket.setdefaulttimeout(0.5)   #set timeout delay

    result = s.connect_ex((target, port))  # if return 0 then port is open else port is close

    if result == 0:
        print(f"Port {port} is OPEN")

    s.close()

print("\nScan Completed")