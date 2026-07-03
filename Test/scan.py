import socket

# កំណត់ IP គោលដៅ (ឧទាហរណ៍៖ IP របស់ម៉ាស៊ីនក្នុង Lab របស់អ្នក)
target = "127.0.0.1" 

def port_scan(port):
    try:
        # បង្កើត socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1) # កំណត់ពេលរង់ចាំ ១ វិនាទី
        
        # ព្យាយាមភ្ជាប់ទៅកាន់ port
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port}: Is OPEN")
        s.close()
    except:
        pass

# ស្កែនពី port ទី ១ ដល់ ១០០
for p in range(1, 101):
    port_scan(p)