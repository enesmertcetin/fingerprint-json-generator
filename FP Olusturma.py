import json
import hashlib
import random
import string
import os

# JSON dosyalarının bulunduğu klasörler
json_folder = "FPLER"
webgl_folder = "FPLER2"  # webgl_properties ve storage için farklı klasör

# Hash oluşturulacak alanlar ve ilgili uzunluklar
hash_lengths = {
    "canvas": 230,
    "webgl": 230,
    "rectangles": 824,
    "audio": 328,
    "battery": 142
}

# JSON dosya listelerini al
json_files = [f for f in os.listdir(json_folder) if f.endswith(".json")]
webgl_files = [f for f in os.listdir(webgl_folder) if f.endswith(".json")]

# Rastgele belirli uzunlukta SHA-256 hash üretme fonksiyonu
def generate_custom_length_hash(length):
    """Belirtilen uzunlukta rastgele bir SHA-256 hash üretir."""
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    hash_output = hashlib.sha256(random_string.encode('utf-8')).hexdigest()
    
    # Eğer hash uzunluğu istenenden kısa ise, tekrar eden hashler eklenerek uzunluğu tamamlanır.
    while len(hash_output) < length:
        extra_hash = hashlib.sha256(hash_output.encode('utf-8')).hexdigest()
        hash_output += extra_hash
    
    return hash_output[:length]  # Fazla kısmı kes

# Tüm JSON dosyalarını oku
json_data_list = []
for file in json_files:
    with open(os.path.join(json_folder, file), "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            json_data_list.append({"data": data, "file": file})  # Dosya adını ayrı sakla
        except json.JSONDecodeError:
            pass  # Hatalı JSON dosyalarını atla

webgl_data_list = []
for file in webgl_files:
    with open(os.path.join(webgl_folder, file), "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            webgl_data_list.append({"data": data, "file": file})  # Dosya adını ayrı sakla
        except json.JSONDecodeError:
            pass  # Hatalı JSON dosyalarını atla



# Kullanıcının belirlediği dosya yolunu al
target_folder = "olusturulan"
os.makedirs(target_folder, exist_ok=True)

# 10,000 adet sahte JSON oluştur
for i in range(1000):
    # Her seferinde farklı bir JSON seç
    fixed_source = random.choice(json_data_list)
    webgl_source = random.choice(webgl_data_list)
    
    fixed_source_json = fixed_source["data"].copy()
    webgl_source_json = webgl_source["data"].copy()
    
    # `file` anahtarını sahte JSON'dan kaldır
    fixed_source_json.pop("file", None)
    
    fake_json = fixed_source_json.copy()
    
    source_info = {
        "fixed_json": fixed_source["file"],
        "webgl_json": webgl_source["file"]
    }

    # webgl_properties ve storage farklı klasörden alınacak
    for key in ["width", "height", "attr", "ua", "useragentdata", "css", "ChromeApp", "ChromeRuntime"]:
        if key in webgl_source_json:
            fake_json[key] = webgl_source_json[key]
    
    # Rastgele hash değerlerini oluştur ve ekle (belirtilen uzunluklarda)
    for key, length in hash_lengths.items():
        fake_json[key] = generate_custom_length_hash(length)

    # Yeni sahte JSON'u kaydet
    fake_json_path = os.path.join(target_folder, f"fake_fingerprint_{i+1}.json")
    with open(fake_json_path, "w", encoding="utf-8") as f:
        json.dump(fake_json, f, indent=4)
    
    print(f"Fake fingerprint JSON oluşturuldu: {fake_json_path}")
    print("Kaynak dosya bilgileri:")
    print(json.dumps(source_info, indent=4))
