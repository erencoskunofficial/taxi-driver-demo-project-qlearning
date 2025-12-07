# Taxi Driver - Q-Learning Projesi

Bu proje, OpenAI Gym Taxi ortamından esinlenerek geliştirilmiş özel bir Q-Learning uygulamasıdır. Taksi, grid üzerinde yolcuları alıp hedef noktalara bırakmayı öğrenir.

## Proje Hakkında

Klasik Taxi-v3 ortamından farklı olarak bu projede:

- **6x6 grid** üzerinde çalışır
- **5 farklı konum** yolcu alma/bırakma noktası olarak tanımlanmıştır
- **Engeller (kırmızı hücreler)** eklenmiştir, taksi bu hücrelere giremez
- **Q-Table dosyaya kaydedilir**, böylece eğitim bir kez yapılır ve sonraki çalıştırmalarda direkt kullanılır

## Dosya Yapısı

```
taxi-driver-qlearning/
├── taxi_env.py    # Özel taxi environment sınıfı
├── train.py       # Q-Learning eğitim scripti
├── play.py        # Eğitilmiş modeli görselleştirme
└── q_taxi6.npy    # Kaydedilmiş Q-Table
```

## Environment Detayları

### Grid Yapısı
- 6x6 boyutunda grid
- 5 lokasyon: (0,0), (0,4), (4,0), (4,3), (5,5)
- Engel hücreleri: (2,2), (2,3), (3,2), (3,3), (1,4)

### Aksiyonlar
| Index | Aksiyon |
|-------|---------|
| 0 | Aşağı |
| 1 | Yukarı |
| 2 | Sağ |
| 3 | Sol |
| 4 | Yolcu Al |
| 5 | Yolcu Bırak |

### Ödül Sistemi
| Durum | Ödül |
|-------|------|
| Her adım | -1 |
| Geçersiz aksiyon | -10 |
| Yolcu alma | +10 |
| Yolcu bırakma (hedef) | +20 |

## Q-Learning Parametreleri

- **Learning Rate (α):** 0.1
- **Discount Factor (γ):** 0.95
- **Epsilon başlangıç:** 1.0
- **Epsilon minimum:** 0.05
- **Epsilon decay:** 0.9995
- **Episode sayısı:** 10000

## Kurulum

```bash
pip install numpy pygame
```

## Kullanım

### Eğitim
```bash
python train.py
```
Eğitim tamamlandığında `q_taxi6.npy` dosyası oluşturulur.

### Görselleştirme
```bash
python play.py
```
Eğitilmiş taksiyi Pygame penceresi üzerinde izleyebilirsiniz.

## Görselleştirme Açıklaması

- **Sarı kare (T):** Taksi
- **Mavi daire:** Yolcu (alınmayı bekliyor)
- **Yeşil yıldız:** Hedef nokta
- **Kırmızı hücreler:** Engeller (girilemez)
- **Gri hücreler:** Geçilebilir alanlar

## Nasıl Çalışır?

1. Taksi rastgele bir konumda başlar
2. Yolcu 5 lokasyondan birinde bekler
3. Hedef, yolcunun bulunduğu yerden farklı bir lokasyondur
4. Taksi önce yolcuya gider ve onu alır
5. Sonra hedefe gider ve yolcuyu bırakır
6. Episode tamamlanır

Q-Learning algoritması, deneme-yanılma yoluyla en optimal rotayı öğrenir. Epsilon-greedy stratejisi sayesinde başlangıçta rastgele keşif yapar, zamanla öğrendiği bilgileri kullanmaya başlar.

## Notlar

- Q-Table bir kez eğitildikten sonra `q_taxi6.npy` dosyasından yüklenir
- Yeniden eğitim için `train.py` çalıştırılmalıdır
- Ödül değerleri `taxi_env.py` içindeki `step` fonksiyonundan değiştirilebilir

