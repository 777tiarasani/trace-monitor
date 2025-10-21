#!/usr/bin/env python3
import subprocess
import re

# Daftar website yang ingin diuji
targets = ["www.netacad.com", "www.google.com", "www.cisco.com"]

def trace_route(host):
    print(f"\n=== Tracing route to {host} ===")
    try:
        # Jalankan perintah traceroute
        result = subprocess.run(["traceroute", "-n", host],
                                capture_output=True, text=True, timeout=30)
        output = result.stdout
        
        # Hitung jumlah hop dan rata-rata waktu
        hops = re.findall(r"\d+\s+([\d.]+\s+){1,3}([\d.]+\s+ms)", output)
        hop_count = len(hops)
        times = [float(re.search(r"(\d+\.\d+)", hop[1]).group(1)) for hop in hops if re.search(r"(\d+\.\d+)", hop[1])]
        avg_time = sum(times) / len(times) if times else 0
        
        print(output)
        print(f"Total hops: {hop_count}")
        print(f"Average hop time: {avg_time:.2f} ms")
        
        # Evaluasi hasil
        if avg_time < 100:
            status = "Good connection ✅"
        elif avg_time < 200:
            status = "Moderate connection ⚠️"
        else:
            status = "Poor connection ❌"
        
        print(f"Status: {status}")
    except Exception as e:
        print(f"Error tracing {host}: {e}")

# Jalankan traceroute untuk semua target
for site in targets:
    trace_route(site)

