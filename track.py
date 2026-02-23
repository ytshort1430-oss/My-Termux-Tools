import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import os
import time

# Terminal Clear
os.system('clear')

print("\033[95m" + "×"*45)
print("      RAHUL'S NUMBER INTELLIGENCE v1.0")
print("          TARGET: 6353872473")
print("×"*45 + "\033[0m")

# Number Input
number = input("\n\033[94m[?] Enter Mobile Number (with +91): \033[0m")

try:
    print("\033[95m[+] Bypassing Gateway...")
    time.sleep(1)
    
    # Parsing
    parsed_num = phonenumbers.parse(number)
    
    # Details Extraction
    location = geocoder.description_for_number(parsed_num, "en")
    operator = carrier.name_for_number(parsed_num, "en")
    time_zone = timezone.time_zones_for_number(parsed_num)

    # Output
    print("\n\033[92m[✔] SCAN COMPLETED SUCCESSFULLY\033[0m")
    print(f"\033[1;97m[•] LOCATION : \033[0m\033[1;92m{location}\033[0m")
    print(f"\033[1;97m[•] CARRIER  : \033[0m\033[1;92m{operator}\033[0m")
    print(f"\033[1;97m[•] TIMEZONE : \033[0m\033[1;92m{time_zone}\033[0m")

except Exception as e:
    print(f"\n\033[91m[!] ERROR: {e}\033[0m")

print("\n\033[95m" + "×"*45 + "\033[0m")

