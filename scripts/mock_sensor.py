import paho.mqtt.client as mqtt
import time
import json
import random
import base64

# Sistem Konfigürasyonu
BROKER = "localhost"  
PORT = 1883
TOPIC = "meteo/up" 

# İstemciyi Başlat
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "city_fleet_simulator")
client.connect(BROKER, PORT, 60)

print(f"[{BROKER}:{PORT}] adresindeki ana omurgaya bağlanıldı.")
print("Akıllı Şehir Simülasyonu Başlatıldı: Meteo, Zhaga ve AI Vision verileri pompalanıyor...")
print("-" * 50)

try:
    while True:
        
        meteo_payload = {
            "device_type": "meteo_station",
            "temperature": round(random.uniform(20.0, 35.0), 2),
            "humidity": round(random.uniform(40.0, 70.0), 2),
            "lux_level": random.randint(100, 1000),
            "gnss_lat": round(random.uniform(40.8, 41.2), 6),
            "gnss_lon": round(random.uniform(29.0, 30.0), 6)
        }
        
        
        zhaga_payload = {
            "device_type": "zhaga_node",
            "power_watt": round(random.uniform(10.0, 150.0), 2),
            "voltage": round(random.uniform(215.0, 230.0), 1),
            "dimming_level": random.randint(10, 100),
            "node_temp": round(random.uniform(30.0, 60.0), 1),
            "status": 1
        }
        
        
        vision_payload = {
            "device_type": "ai_camera",
            "people_count": random.randint(0, 50),
            "vehicle_count": random.randint(0, 120),
            # %5 ihtimalle sistemde anomali (kavga, kaza vb.) tespit simülasyonu
            "anomaly_detected": random.choices([0, 1], weights=[95, 5])[0], 
            "active_status": 1
        }
        
        
        for payload in [meteo_payload, zhaga_payload, vision_payload]:
            json_str = json.dumps(payload)
            b64_str = base64.b64encode(json_str.encode('utf-8')).decode('utf-8')
            final_packet = json.dumps({"data": b64_str})
            
            client.publish(TOPIC, final_packet)
        
        print("Tüm ağ düğümlerinden (Meteo, Zhaga, Vision) paketler merkeze iletildi.")
        
        
        time.sleep(2)

except KeyboardInterrupt:
    print("\nSimülasyon durduruldu. Sistem uykuya geçti.")
    client.disconnect()