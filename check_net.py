from scapy.all import get_working_ifaces, conf

def verify_setup():
    print("--- SHADOW-WATCH ENVIRONMENT CHECK ---")
    
    # Check 1: Interfaces
    ifaces = get_working_ifaces()
    if ifaces:
        print(f"[SUCCESS] Found {len(ifaces)} active network interfaces.")
        for i in ifaces:
            # We filter for interfaces that have an IP to keep it clean
            if i.ip != "0.0.0.0":
                print(f"    -> {i.name} (IP: {i.ip})")
    else:
        print("[FAILURE] No active interfaces found. Is Npcap installed?")

    # Check 2: Scapy Permissions
    print(f"\n[INFO] Scapy Version: {conf.version}")
    print("---------------------------------------")

if __name__ == "__main__":
    verify_setup()
