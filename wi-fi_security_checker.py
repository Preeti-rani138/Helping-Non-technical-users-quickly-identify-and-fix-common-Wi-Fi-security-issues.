import pywifi
from pywifi import const
import time

def check_wifi_security():
    wifi = pywifi.PyWiFi()
    iface = wifi.interfaces()[0]  # First wireless interface
    iface.scan()  # Start scanning
    time.sleep(2)  # Wait a bit for results

    results = iface.scan_results()

    print("Nearby Wi-Fi Networks and Their Security Levels:\n")
    for network in results:
        ssid = network.ssid
        auth_type = network.akm[0] if network.akm else const.AKM_TYPE_NONE

        print(f"📶 SSID: {ssid}")
        if auth_type == const.AKM_TYPE_NONE:
            print("   ❌ Security: OPEN (No password!)")
            print("   🔐 Recommendation: Avoid connecting or secure your router.")
        elif auth_type == const.AKM_TYPE_WEP:
            print("   ⚠️ Security: WEP (Very old and weak)")
            print("   🔐 Recommendation: Upgrade to WPA2 or WPA3 in router settings.")
        elif auth_type == const.AKM_TYPE_WPA:
            print("   ✅ Security: WPA (Better, but still older)")
        elif auth_type == const.AKM_TYPE_WPA2:
            print("   ✅ Security: WPA2 (Good)")
        else:
            print("   ✅ Security: WPA3 or unknown (Likely good)")

        print("-" * 40)

check_wifi_security()
