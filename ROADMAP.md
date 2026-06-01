# Uçarlar Kuruyemiş - Premium E-Ticaret Yol Haritası (Roadmap)

## 1. Mevcut Durum (Ne Yaptık?)
Bir yazılım mimarı olarak projeyi en sağlam temeller üzerine inşa ettik. Şu an elimizde olanlar:
*   **Backend (FastAPI & Clean Architecture):** SQL Server (Kullanıcı/Sipariş) ve MongoDB (Ürün/Sepet) hibrit veritabanı altyapısı yazıldı. Saniyenin binde biri sürede gerçekleşebilecek stok çakışmalarını (Race Condition) önleyen iş mantığı kuruldu.
*   **Frontend (Next.js & Premium UI):** Modern, akıcı, lüks bir his veren arayüz tasarlandı. Kullanıcı sepet mantığı (Tarayıcı hafızasıyla) aktif edildi. Ürün listeleme ve detay sayfaları yapay zeka ile üretilmiş görsellerle desteklendi.
*   **DevOps (Docker):** Veritabanlarını tek tıkla kurmayı sağlayan `docker-compose.yml` dosyası hazırlandı.

**Özetle:** Projenin dış iskeleti, sunum katmanı ve veri akış teorisi tamamlandı. Ancak şu an Frontend kendi içinde sanal verilerle (Mock Data) çalışıyor; henüz yazdığımız Backend API'sine bağlanmış değil.

---

## 2. Eksikler ve Yapılacaklar (Gerçek Bir E-Ticaret İçin Fazlar)

### Faz 2: Backend-Frontend Tam Entegrasyonu (Şu anki hedefimiz)
*   Frontend'deki sahte verilerin (Mock Data) silinmesi.
*   Backend API (CORS ayarları) ile Next.js'in haberleştirilmesi.
*   SQL Server ve MongoDB tablolarına başlangıç test verilerinin (Seed Data) girilmesi.

### Faz 3: Kullanıcı ve Kimlik Doğrulama (Auth)
*   JWT (JSON Web Token) tabanlı güvenli üye kayıt ve giriş sistemi.
*   Kullanıcıların adreslerini ve geçmiş siparişlerini görebileceği "Hesabım" (Profile) sayfası.

### Faz 4: Admin Paneli (Yönetim Ekranı)
*   Sizin (Mağaza yöneticisinin) yeni ürün ekleyebileceği, stok güncelleyebileceği ve gelen siparişlerin durumunu (Kargoya Verildi, İptal Edildi) değiştirebileceği yetkilendirilmiş bir arayüz.
*   Satış analitiği grafikleri.

### Faz 5: Ödeme Sistemi (Sanal POS) Entegrasyonu
*   Iyzico, PayTR veya Stripe gibi Türkiye'de geçerli bir sanal POS altyapısının API ile entegre edilmesi.
*   Bankadan dönen "Ödeme Başarılı" yanıtıyla (`/webhooks/payment-callback`) ürün stoklarının veritabanından kalıcı olarak düşülmesi.

### Faz 6: Canlıya Alma (Deployment & Production)
*   Projeyi bir uzak sunucuya (AWS, DigitalOcean veya Hetzner) taşıma.
*   Nginx, SSL sertifikası (HTTPS) kurulumu ve alan adınızın (`ucarlarkuruyemis.com`) yönlendirilmesi.

---

## 3. Sizin Yapmanız Gerekenler (Geliştirici Rolünüz)

Bir sistem mimarı olarak kodları ben yazacağım, ancak sizin fiziki bilgisayarınızda şu hazırlıkları yapmanız (veya yapmış olmanız) gerekiyor:

1.  **Docker Desktop'ın Çalışması:** Arka planda Docker uygulamasının açık ve çalışıyor olması şart.
2.  **Veritabanlarını Ayağa Kaldırma:** Proje dizininde (Powershell üzerinden) `docker-compose up -d` komutunu çalıştırarak SQL Server ve MongoDB konteynerlerini başlatmalısınız.
3.  **Veritabanı İnceleme Araçları (Opsiyonel ama Tavsiye Edilir):**
    *   Verileri görsel olarak görebilmek için **SQL Server Management Studio (SSMS)** veya **DBeaver** kurun.
    *   MongoDB'yi görmek için **MongoDB Compass** kurun.
4.  **Faz 5 Geldiğinde:** Seçtiğiniz bir ödeme firmasından (Örn: Iyzico) "Geliştirici Test Hesabı" açarak API anahtarlarını bana iletmeniz gerekecek.

> *Siz altyapıyı hazır tuttuğunuz sürece, ben komutları, kodları ve entegrasyonları sırasıyla inşa edip projeyi ayağa kaldıracağım.*
