import re
import os

f = r"C:\download-2025.3.17_11.50.53-root-(192.168.0.166)\SendAutomaticSAP-GrupoBi\ScriptBitAutomatizacion\src\consultas\ConsultasArauca\skubaako.sql"

with open(f, 'r', encoding='utf-8') as file:
    content = file.read()

content = re.sub(r'\{(?!\d+\})', '#', content)

with open(f, 'w', encoding='utf-8') as file:
    file.write(content)

print("Fixed skubaako.sql")
