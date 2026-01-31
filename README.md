\# Film\_kelime\_yakalayicisi



\## Amaç

Filmlerde el ile toplanan kelime ve anlamlarını, sadece filmin adını belirterek yapılmasını sağlayan program. Çünkü bir süre sonra film izlemek zahmete dönüşüyor, not almaya mı geldik film izlemeye mi? Filmi sadece film için izleyince de fayda kısmını atlamış gibi hissediyor insan, sanki not almam gereken, kaçırdığım pek çok kelime var... İşte amaç, insanları bu zahmetten kurtarmaktır.



\## Veri Kaynağı

Veri olarak filmlerin İngilizce-Türkçe subtitles dosyalarını internetten indirmeyi düşünüyorum.



\## Hedef

Tüm kelimeler incelemeden geçirilir, Kelime adayları PUANLANIR ve sıralanır. Seviyeye göre.



\## Metrik

Kullanıcıya kendi seviyesinde kelimeler önerebiliyor muyuz ve bu kelimeler doğru olarak sunuluyor mu?



\## Altyazılar

Düzgün bir siteden indirilmeli, dosya adını düzenleyecek kod da yazılabilir. Olay budur.



## subtitle_loader.py

Bu dosya, kullanıcıdan alınan `.srt` altyazı dosyalarını
parse ederek zaman, metin ve indeks bilgilerini ayırır.

### Kullanım
1. Kendi `.srt` dosyanızı `data/raw/` klasörüne koyun
2. `subtitle_loader.py` içinden fonksiyonları çağırın

### Not
Altyazı dosyaları GitHub'a eklenmemiştir.