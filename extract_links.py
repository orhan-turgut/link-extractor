import re

def extract_links(input_file, output_file):
    try:
        # Metin dosyasını oku
        with open(input_file, "r", encoding="utf-8") as file:
            text = file.read()
        
        # URL deseni
        pattern = r"(https?://[^\s]+|www\.[^\s]+)"
        
        # Linkleri bul
        links = re.findall(pattern, text)
        
        # Linkleri dosyaya yazdır
        with open(output_file, "w", encoding="utf-8") as out_file:
            for link in links:
                out_file.write(link + "\n")
        
        print(f"{len(links)} link '{output_file}' dosyasına kaydedildi.")
    except Exception as e:
        print(f"Hata oluştu: {e}")

# Kullanım
giris_dosyasi = "links.txt"  # Kaynak metin dosyası
target_dosyasi = "links_out.txt"  # Çıktı dosyası
extract_links(giris_dosyasi, target_dosyasi)
