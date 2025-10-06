import qrcode

ssid = "XXXXXX"
password = "XXXXXX"

wifi_info = f"WIFI:T:WPA;S:{ssid};P:{password};;"
img = qrcode.make(wifi_info)
img.save("wifi.png")
