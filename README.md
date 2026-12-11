# Mini CPU Akümülatör Simülatörü

BLM101 Bilgisayar Mühendisliğine Giriş dönem projesi (4. Proje).

## Öğrenci bilgileri
- **Ad Soyad:** Enes Tuna
- **Öğrenci No:** 26360859423
- **Bölüm:** Bilgisayar Mühendisliği, Bursa Teknik Üniversitesi

## Proje
**Proje konusu:** 4. Proje - Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü

Python'da basit bir CPU simülatörü yazarak getir, çöz, yürüt döngüsünün nasıl çalıştığını gösterdim.

## Kurulum ve çalıştırma
- **Python sürümü:** Python 3.6 veya üzeri (Python 3.13 ile denendi).
- **Ek paket:** gerekmez, sadece standart Python kullanılıyor.

```bash
git clone https://github.com/enestna/BLM101_26360859423_EnesTuna.git
cd BLM101_26360859423_EnesTuna
python src/cpu_simulator.py
```

## Komut kümesi
| Komut | Ne yapar |
|---|---|
| `LOAD X` | ACC'ye X sayısını koyar |
| `ADD X` | ACC'ye X ekler |
| `SUB X` | ACC'den X çıkarır |
| `MUL X` | ACC'yi X ile çarpar |
| `HALT` | Programı durdurur |

Komutlar klavyeden tek tek giriliyor. Büyük/küçük harf fark etmiyor, kod `upper()` ile hepsini büyük harfe çeviriyor. HALT girilince komut alma bitiyor. Programın nerede bittiğini HALT gösterdiği için sonda olması şart.

## Örnek çalıştırma
```
komutlari girin btirmek için halt girin
komutu girin: LOAD 10
komutu girin: ADD 5
komutu girin: SUB 3
komutu girin: HALT
IR:LOAD 10 | PC:1 | Akümülatör:10
IR:ADD 5 | PC:2 | Akümülatör:15
IR:SUB 3 | PC:3 | Akümülatör:12
halt: program durdu sonuc : 12
```

Hatalı girişler:
```
komutlari girin btirmek için halt girin
komutu girin: ADD
hatali komut,tekrar girin
komutu girin: ADD x
hatali komut,tekrar girin
komutu girin: JMP 3
hatali komut,tekrar girin
komutu girin: 
hatali komut,tekrar girin
komutu girin: HALT
halt: program durdu sonuc : 0
```

## Mimari ve algoritma

### Akümülatör tabanlı mimari
Akümülatör tabanlı işlemcide hesap için tek bir yazmaç var: ACC. ALU'nun bir girdisi her zaman ACC, diğer girdisi talimattaki işlenen. İşlem bitince sonuç yine ACC'ye yazılıyor. Yani ACC hem girdi hem sonuç. Bir sonraki talimat da bu sonucun üstüne çalışıyor.

Örnek: ACC = 10 iken `ADD 5` → ALU 10 + 5 yapar → ACC = 15

### Fonksiyonlar
- `gecerli_mi()`: girilen satır geçerli mi kontrol eder
- `komut_al()`: komutları alır, hafiza listesine ekler
- `coz()`: komutu işlem kodu ve sayı olarak ayırır
- `yurut()`: işlemi yapar, ACC'nin yeni değerini döndürür
- `calistir()`: makine döngüsünü çalıştırır

Kim kimi çağırıyor?
- main → `komut_al()` → `gecerli_mi()`
- main → `calistir()` → `coz()` ve `yurut()`

### Makine döngüsü
`calistir()` içindeki while döngüsü makine döngüsünün kendisi.
- **Getir:** `ir = hafiza[pc]` ve `pc = pc + 1`
- **Çöz:** `islem, deger = coz(ir)`
- **Yürüt:** `Akümülatör = yurut(islem, deger, Akümülatör)`

Her turun sonunda IR, PC ve ACC ekrana yazdırılıyor. HALT gelince break ile döngüden çıkılıyor. Bizim kodda komut listesi biterse de döngü bitiyor (`pc < len(hafiza)`).

PC, komut yürütülmeden önce arttığı için ekranda hep bir sonraki komutun adresini gösteriyor.

### Hata kontrolleri
`gecerli_mi()` şunlara bakıyor:
- Tek kelimeyse sadece HALT olabilir.
- İki kelimeyse ilki LOAD, ADD, SUB ya da MUL, ikincisi tam sayı olmalı.
- Bunun dışındaki her şey hatalı sayılıyor.

Reddedilen girişler: `ADD` (sayı yok), `ADD x` (x sayı değil), `JMP 3` (böyle bir komut yok), boş satır (komut yok). Hatalı girişte uyarı verip komutu tekrar istiyor.

## Dosyalar
- `src/cpu_simulator.py`: simülatörün kodu
- `sunum.pdf`: konu anlatım sunumu (30 sayfa)
- `README.md`: bu dosya

## Kaynaklar
- Brookshear, J. G. ve Brylow, D. Computer Science: An Overview, 12. baskı, Küresel Baskı. Pearson, 2015 (Türkçe çevirisi: Bilgisayar Bilimine Giriş). Bölüm 2.1 ve 2.3.
- Patterson, D. A. ve Hennessy, J. L. Computer Organization and Design: The Hardware/Software Interface, 3. baskı, "In More Depth: Instruction Set Styles": https://course.ccs.neu.edu/cs3650/ssl/TEXT-CD/Content/COD3e/InMoreDepth/IMD2-Instruction-Set-Styles.pdf
