import numpy as np

# 1. Maddeler: Tek boyutlu array oluşturma ve bilgileri
print("--- 1. Madde: Tek Boyutlu Array ---")
# Array'i oluştururken 'dtype=int' ile tipini belirtiyoruz.
array_tek = np.array([1, 2, 3, 4, 5], dtype=int)
print("Oluşturulan Array:\n", array_tek)
print("Boyutu (ndim):", array_tek.ndim)
print("Şekli (shape):", array_tek.shape) # shape, array'in boyutlarını (eleman sayısı) verir
print("Eleman Sayısı (size):", array_tek.size)
print("Veri Tipi (dtype):", array_tek.dtype)

print("\n")

# 2. Maddeler: İki ve Üç boyutlu array oluşturma ve bilgileri
print("--- 2. Madde: İki ve Üç Boyutlu Arrayler ---")
array_iki = np.array([
    [1, 2, 6, 7],
    [4, 3, 9, 5]
]
)
print("İki Boyutlu Array:\n", array_iki)
print("Boyutu (ndim):", array_iki.ndim)
print("Şekli (shape - Satır, Sütun):", array_iki.shape)
print("Toplam Eleman Sayısı:", array_iki.size)
print("\n")

array_uc = np.array([
    [[7, 5, 14], [21, 8, 11]],
    [[8, 6, 20], [14, 3, 9]]
])
print("Üç Boyutlu Array:\n", array_uc)
print("Boyutu (ndim):", array_uc.ndim)
print("Şekli (shape - Blok, Satır, Sütun):", array_uc.shape)
print("Toplam Eleman Sayısı:", array_uc.size)

print("\n")

# 3. Maddeler: Arrayler üzerinde indexleme işlemi
print("--- 3. Madde: Indexleme İşlemi (Elemanlara Ulaşma) ---")
# İki boyutlu array: [[1, 2, 6, 7], [4, 3, 9, 5]]
print("İki boyutlu arraydaki 2 elemanına ulaşım (0. satır, 1. sütun):", array_iki[0, 1])
print("İki boyutlu arraydaki 7 elemanına ulaşım (0. satır, 3. sütun):", array_iki[0, 3])

# Üç boyutlu array: 
# [[[7, 5, 14], [21, 8, 11]], [[8, 6, 20], [14, 3, 9]]]
# 9 elemanı (1. blok, 1. satır, 2. sütun): array_uc[1, 1, 2]
# 5 elemanı (0. blok, 0. satır, 1. sütun): array_uc[0, 0, 1]
print("Üç boyutlu arraydaki 9 elemanına ulaşım (1. blok, 1. satır, 2. sütun):", array_uc[1, 1, 2])
print("Üç boyutlu arraydaki 5 elemanına ulaşım (0. blok, 0. satır, 1. sütun):", array_uc[0, 0, 1])

print("\n")

# 4. Maddeler: Arrayler üzerinde slicing işlemi
print("--- 4. Madde: Slicing İşlemi (Parça Seçme) ---")
# İki boyutlu array: [[1, 2, 6, 7], [4, 3, 9, 5]]
# Satır (:) ve Sütun (1:4 -> 1. indexten başla, 4'e kadar git ama 4'ü dahil etme)
print("İki boyutlu arraydaki 2,6 elemanlarına ulaşım (tüm satırlar, 1. ve 2. sütunlar):")
print(array_iki[:, 1:3]) # 1. ve 2. sütunlar (index 1 ve 2)
print("\n")

# 3, 9, 5 elemanlarına ulaşım (1. satır, 1. indexten başla)
print("İki boyutlu arraydaki 3,9,5 elemanlarına ulaşım (1. satır, 1. indexten sonrası):")
print(array_iki[1, 1:]) # 1. satır (index 1), 1. indexten sonrası
print("\n")

# Üç boyutlu array:
# 21, 8, 11 elemanlarına ulaşım (0. blok, 1. satırın tamamı)
print("Üç boyutlu arraydaki 21,8,11 elemanlarına ulaşım (0. blok, 1. satır):")
print(array_uc[0, 1, :]) # 0. blok, 1. satır, tüm sütunlar
print("\n")

# 6, 20 elemanlarına ulaşım (1. blok, 1. satırın 1. ve 2. sütunları)
print("Üç boyutlu arraydaki 6,20 elemanlarına ulaşım (1. blok, 0. satırın 1. ve 2. sütunları):")
print(array_uc[1, 0, 1:]) # 1. blok, 0. satır, 1. indexten sonrası

print("\n")

# 5. Maddeler: Sıfırlar ve birlerden oluşan 5x3 arrayler ve birleştirme
print("--- 5. Madde: Array Birleştirme (Stacking) ---")
# 5 satır 3 sütunluk arrayler
array_sifirlar = np.zeros((5, 3), dtype=int)
array_birler = np.ones((5, 3), dtype=int)

print("Sıfırlar Arrayi (5x3):\n", array_sifirlar)
print("Birler Arrayi (5x3):\n", array_birler)
print("\n")

# Satır bazında birleştirme (Axis 0 - Dikey birleştirme)
# Üst üste ekler: Toplam 10 satır, 3 sütun olur.
birlestirme_satir = np.vstack((array_sifirlar, array_birler))
print("Satır Bazında (Dikey) Birleştirme (vstack):\n", birlestirme_satir)
print("\n")

# Sütun bazında birleştirme (Axis 1 - Yatay birleştirme)
# Yan yana ekler: Toplam 5 satır, 6 sütun olur.
birlestirme_sutun = np.hstack((array_sifirlar, array_birler))
print("Sütun Bazında (Yatay) Birleştirme (hstack):\n", birlestirme_sutun)