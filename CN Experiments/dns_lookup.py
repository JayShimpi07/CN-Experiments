import socket

def dns_lookup():
    print("=== DNS Lookup Tool ===")
    print("1. Domain to IP (Forward Lookup)")
    print("2. IP to Domain (Reverse Lookup)")
    choice = input("Enter your choice (1 or 2): ")

    if choice == '1':
        domain = input("Enter domain name (e.g. www.google.com): ")
        try:
            ip_address = socket.gethostbyname(domain)
            print(f"✅ The IP address of {domain} is: {ip_address}")
        except socket.gaierror:
            print("❌ Could not resolve domain. Check your input or network connection.")

    elif choice == '2':
        ip = input("Enter IP address (e.g. 8.8.8.8): ")
        try:
            domain_name = socket.gethostbyaddr(ip)
            print(f"✅ The domain name for {ip} is: {domain_name[0]}")
        except socket.herror:
            print("❌ Could not perform reverse lookup. IP may not have a reverse DNS record.")

    else:
        print("⚠️ Invalid choice! Please enter 1 or 2.")

if __name__ == "__main__":
    dns_lookup()
