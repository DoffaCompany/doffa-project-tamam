İŞ: Otopark Yönetim Sistemi (Python)

```
otopark-yonetim-sistemi/
├── main.py
├── parking_lot.py
├── vehicle.py
└── README.md
```

---

### `vehicle.py`
```python
import datetime

class Vehicle:
    """
    Otoparka park eden bir aracı temsil eder.
    """
    def __init__(self, plate_number, vehicle_type):
        self.plate_number = plate_number
        self.vehicle_type = vehicle_type
        self.entry_time = datetime.datetime.now()
        self.spot_number = None

    def __str__(self):
        return f"Plaka: {self.plate_number}, Tip: {self.vehicle_type}, Giriş: {self.entry_time.strftime('%Y-%m-%d %H:%M:%S')}"

```

### `parking_lot.py`
```python
import datetime
from vehicle import Vehicle

class ParkingLot:
    """
    Otoparkın yönetimini sağlayan sınıf.
    Araç park etme, çıkarma ve otopark durumunu görüntüleme işlevlerini içerir.
    """
    def __init__(self, capacity, hourly_rate=5):
        if capacity <= 0:
            raise ValueError("Otopark kapasitesi pozitif bir sayı olmalıdır.")
        self.capacity = capacity
        self.parked_vehicles = {}  # {spot_number: Vehicle_object}
        self.hourly_rate = hourly_rate
        print(f"Otopark {self.capacity} araç kapasitesiyle oluşturuldu. Saatlik ücret: {self.hourly_rate} TL.")

    def park_vehicle(self, plate_number, vehicle_type):
        """
        Belirtilen plakaya ve tipe sahip bir aracı otoparka park eder.
        """
        if len(self.parked_vehicles) >= self.capacity:
            print("Üzgünüz, otopark dolu!")
            return None

        if plate_number in [v.plate_number for v in self.parked_vehicles.values()]:
            print(f"Hata: {plate_number} plakalı araç zaten otoparkta.")
            return None

        # İlk boş yeri bul
        spot_number = 1
        while spot_number in self.parked_vehicles:
            spot_number += 1
        
        vehicle = Vehicle(plate_number, vehicle_type)
        vehicle.spot_number = spot_number
        self.parked_vehicles[spot_number] = vehicle
        print(f"'{plate_number}' plakalı '{vehicle_type}' araç otoparka {spot_number} numaralı yere park edildi.")
        return vehicle

    def unpark_vehicle(self, plate_number):
        """
        Belirtilen plakaya sahip bir aracı otoparktan çıkarır ve ücreti hesaplar.
        """
        vehicle_to_unpark = None
        spot_number = None
        for s_num, vehicle in self.parked_vehicles.items():
            if vehicle.plate_number == plate_number:
                vehicle_to_unpark = vehicle
                spot_number = s_num
                break

        if not vehicle_to_unpark:
            print(f"Hata: '{plate_number}' plakalı araç otoparkta bulunamadı.")
            return None

        exit_time = datetime.datetime.now()
        parking_duration = exit_time - vehicle_to_unpark.entry_time
        
        # Park süresini saat olarak hesapla, küsuratlı saatleri yukarı yuvarla
        total_seconds = parking_duration.total_seconds()
        # Eğer süre 0 ise 1 saat olarak kabul et, aksi takdirde yukarı yuvarla
        hours = max(1, (total_seconds + 3599) // 3600) # (saniye + 59dk 59sn) // 1 saat = yukarı yuvarla
        
        fee = hours * self.hourly_rate

        del self.parked_vehicles[spot_number]
        print(f"'{plate_number}' plakalı araç otoparktan çıktı.")
        print(f"Giriş: {vehicle_to_unpark.entry_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Çıkış: {exit_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Park Süresi: {int(hours)} saat")
        print(f"Toplam Ücret: {fee} TL")
        return vehicle_to_unpark

    def get_status(self):
        """
        Otoparkın mevcut durumunu (dolu/boş yerler, park halindeki araçlar) görüntüler.
        """
        print(f"\n--- Otopark Durumu (Kapasite: {self.capacity}, Dolu: {len(self.parked_vehicles)}, Boş: {self.capacity - len(self.parked_vehicles)}) ---")
        if not self.parked_vehicles:
            print("Otoparkta şu an araç bulunmuyor.")
            return

        for spot_number in sorted(self.parked_vehicles.keys()):
            vehicle = self.parked_vehicles[spot_number]
            print(f"Yer {spot_number}: {vehicle.plate_number} ({vehicle.vehicle_type}) - Giriş: {vehicle.entry_time.strftime('%H:%M:%S')}")
        print("------------------------------------------------------------------")

```

### `main.py`
```python
from parking_lot import ParkingLot

def display_menu():
    """
    Kullanıcıya gösterilecek menüyü yazdırır.
    """
    print("\n--- Otopark Yönetim Sistemi ---")
    print("1. Araç Park Et")
    print("2. Araç Çıkış Yap")
    print("3. Otopark Durumunu Görüntüle")
    print("4. Çıkış")
    print("-------------------------------")

def main():
    """
    Ana uygulama döngüsü ve kullanıcı etkileşimi.
    """
    try:
        capacity = int(input("Otopark kapasitesini girin: "))
        hourly_rate = float(input("Saatlik park ücretini girin (ör: 5): "))
        parking_lot = ParkingLot(capacity, hourly_rate)
    except ValueError as e:
        print(f"Hata: {e}. Lütfen geçerli sayılar girin.")
        return

    while True:
        display_menu()
        choice = input("Seçiminizi yapın: ")

        if choice == '1':
            plate = input("Park edilecek aracın plakasını girin: ").upper()
            vehicle_type = input("Park edilecek aracın tipini girin (örn: araba, motosiklet): ").lower()
            parking_lot.park_vehicle(plate, vehicle_type)
        elif choice == '2':
            plate = input("Çıkış yapacak aracın plakasını girin: ").upper()
            parking_lot.unpark_vehicle(plate)
        elif choice == '3':
            parking_lot.get_status()
        elif choice == '4':
            print("Otopark Yönetim Sistemi'nden çıkılıyor. Hoşça kalın!")
            break
        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()

```

### `README.md`
```markdown
# Otopark Yönetim Sistemi

Bu proje, basit bir konsol tabanlı otopark yönetim sistemi simülasyonudur. Otoparkın kapasitesini belirleyebilir, araçları park edebilir, çıkarabilir ve otoparkın mevcut durumunu görüntüleyebilirsiniz.

## Özellikler

- Belirlenen kapasiteye ve saatlik ücrete sahip bir otopark oluşturma.
- Plaka ve araç tipi ile araçları otoparka park etme (ilk boş yere).
- Araç çıkışında geçen süreye göre park ücreti hesaplama (saatlik ücret, yukarı yuvarlanır).
- Otoparkın mevcut doluluk durumunu (dolu/boş) ve park halindeki araçları (yer numarası, plaka, giriş saati) listeleme.

## Kurulum

1.  Projeyi yerel makinenize klonlayın veya zip olarak indirin.
2.  Python 3 yüklü olduğundan emin olun.
3.  Proje dosyalarını `otopark-yonetim-sistemi` adında bir klasöre yerleştirin.

## Kullanım

1.  Terminal veya komut istemcisini açın.
2.  Proje dizinine gidin:
    ```bash
    cd otopark-yonetim-sistemi
    ```
3.  Ana uygulamayı çalıştırın:
    ```bash
    python main.py
    ```
4.  Uygulama başladığında, önce otopark kapasitesini ve saatlik ücreti (örneğin 5 TL) girmeniz istenecektir.
5.  Ardından, aşağıdaki menü seçenekleriyle etkileşim kurabilirsiniz:
    -   `1. Araç Park Et`: Yeni bir aracı otoparka alır. Plaka ve araç tipi girmeniz istenir.
    -   `2. Araç Çıkış Yap`: Otoparktan bir aracı çıkarır ve park ücretini hesaplar. Plaka girmeniz istenir.
    -   `3. Otopark Durumunu Görüntüle`: Otoparkın mevcut doluluk durumunu ve park halindeki araçları gösterir.
    -   `4. Çıkış`: Uygulamadan çıkar.

## Proje Yapısı

```
otopark-yonetim-sistemi/
├── main.py             # Ana uygulama mantığı ve kullanıcı arayüzü
├── parking_lot.py      # Otopark yönetimi için sınıf (kapasite, park etme, çıkarma, durum)
├── vehicle.py          # Araç nesnesi için sınıf (plaka, tip, giriş zamanı)
└── README.md           # Proje açıklaması ve kullanım talimatları
```

## Geliştirme Notları

-   Veriler şu an için sadece uygulamanın çalıştığı süre boyunca bellekte tutulmaktadır. Uygulama kapatıldığında tüm veriler sıfırlanır. Kalıcı depolama (veritabanı, dosya vb.) entegrasyonu yapılmamıştır.
-   Ücretlendirme basit bir saatlik tarifeye dayanmaktadır ve her tam veya eksik saat, tam saat olarak yukarı yuvarlanır (örn. 1 dakika park eden de 1 saat ücreti öder).
-   Geliştirilmeye açık özellikler arasında farklı araç tipleri için farklı park yerleri, rezervasyon sistemi, çok katlı otopark desteği, veritabanı entegrasyonu ve grafiksel kullanıcı arayüzü (GUI) bulunabilir.
```