import socket
from common import * 

HOST = '127.0.0.1'
PORT = 65432

def start_sender():
    print("\nCLIENT 1: DATA SENDER")
    text = input("Gönderilecek Metni Girin: ")
    
    print("\nHata Tespit Yöntemi Seçin:")
    print("1. Parity Bit (Simple)")
    print("2. 2D Parity (Matrix)")
    print("3. CRC (CRC-16)")
    print("4. Hamming Code")
    print("5. Internet Checksum")
    
    choice = input("Seçiminiz (1-5): ")
    
    method = "UNKNOWN"
    control_info = ""
    
    if choice == '1':
        method = "PARITY"
        control_info = parity(text)
    elif choice == '2':
        method = "2DPARITY"
        control_info = matrix_parity(text)
    elif choice == '3':
        method = "CRC"
        control_info = crc_16(text)
    elif choice == '4':
        method = "HAMMING"
        control_info = hamming(text)
    elif choice == '5':
        method = "CHECKSUM"
        control_info = checksum(text)
    else:
        print("Geçersiz seçim! Varsayılan olarak CRC seçildi.")
        method = "CRC"
        control_info = crc_16(text)

    packet = f"{text}|{method}|{control_info}"
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            s.sendall(packet.encode('utf-8'))
            print(f"\n[GÖNDERİLDİ] Paket: {packet}")
            print(f"Yöntem: {method}")
            print(f"Kontrol Bilgisi: {control_info}")
    except ConnectionRefusedError:
        print("Hata: Server (receiver.py veya server.py) açık değil.")

if __name__ == "__main__":
    start_sender()