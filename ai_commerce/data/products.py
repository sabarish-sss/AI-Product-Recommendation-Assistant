"""
Royal Graphite Commerce — products.py  v9.0
Real-world Indian market pricing, realistic product names,
Unsplash/Pexels image URLs, enhanced recommendation logic,
comparison attributes, trend signals, and segment intelligence.
"""

import pandas as pd
import numpy as np
import random
import math
from urllib.parse import quote_plus


# ─── Guaranteed Per-Product Image System ──────────────────────────────────────
# This creates a unique online image URL for every product using product name,
# brand, category, and product id. No manual image download is required.
def product_image_url(name: str, category: str, brand: str, product_id: int) -> str:
    clean_query = f"{brand} {name} {category}".replace("&", "and").replace("/", " ")
    query = quote_plus(clean_query)
    return f"https://loremflickr.com/900/520/{query}?lock={product_id}"


def fallback_category_image(category: str) -> str:
    """Fallback image if a browser cannot load a product-specific URL."""
    category = str(category).lower()
    if "laptop" in category:
        return "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=900&h=520&fit=crop&q=80"
    if "smartphone" in category or "mobile" in category:
        return "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=900&h=520&fit=crop&q=80"
    if "earbud" in category or "audio" in category:
        return "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=900&h=520&fit=crop&q=80"
    if "watch" in category:
        return "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=900&h=520&fit=crop&q=80"
    if "home" in category:
        return "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=900&h=520&fit=crop&q=80"
    if "kitchen" in category:
        return "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=900&h=520&fit=crop&q=80"
    if "gaming" in category:
        return "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=900&h=520&fit=crop&q=80"
    if "office" in category:
        return "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=900&h=520&fit=crop&q=80"
    return "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=900&h=520&fit=crop&q=80"


# ─── Per-product image URLs (Unsplash direct links) ───────────────────────────
# Format: (name, brand, price_inr, rating, reviews, tags, image_url, specs)

REAL_PRODUCTS = {
    "Smartphones": [
        ("Samsung Galaxy S24 Ultra 256GB", "Samsung", 134999, 4.6, 12400,
         ["5G Support", "AI Camera", "AMOLED Display", "Fast Charging", "S-Pen Included"],
         "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5000mAh", "Camera": "200MP", "Display": "6.8\" QHD+", "Processor": "Snapdragon 8 Gen 3"}),
        ("Samsung Galaxy S24 FE 128GB", "Samsung", 44999, 4.4, 8700,
         ["5G Support", "AMOLED Display", "Fast Charging", "Gaming Processor"],
         "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "128GB", "Battery": "4700mAh", "Camera": "50MP", "Display": "6.7\" FHD+", "Processor": "Exynos 2500"}),
        ("Samsung Galaxy A55 5G 128GB", "Samsung", 34999, 4.4, 9800,
         ["5G Support", "AMOLED Display", "Made in India", "IP67 Waterproof"],
         "https://images.unsplash.com/photo-1580910051074-3eb694886505?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "128GB", "Battery": "5000mAh", "Camera": "50MP", "Display": "6.6\" FHD+", "Processor": "Exynos 1480"}),
        ("Samsung Galaxy A35 5G 128GB", "Samsung", 26999, 4.3, 7200,
         ["5G Support", "Made in India", "Budget Friendly", "AMOLED Display"],
         "https://images.unsplash.com/photo-1601784551446-20c9e07cdbdb?w=500&h=360&fit=crop&q=80",
         {"RAM": "6GB", "Storage": "128GB", "Battery": "5000mAh", "Camera": "50MP", "Display": "6.6\" FHD+", "Processor": "Exynos 1380"}),
        ("Samsung Galaxy M15 5G 128GB", "Samsung", 13999, 4.2, 5600,
         ["5G Support", "Budget Friendly", "Made in India", "Long Battery Backup"],
         "https://images.unsplash.com/photo-1565849904461-04a58ad377e0?w=500&h=360&fit=crop&q=80",
         {"RAM": "4GB", "Storage": "128GB", "Battery": "6000mAh", "Camera": "50MP", "Display": "6.5\" FHD+", "Processor": "Dimensity 6100+"}),
        ("OnePlus 13 256GB", "OnePlus", 69999, 4.7, 15200,
         ["5G Support", "Fast Charging", "Gaming Processor", "AMOLED Display", "Hasselblad Camera"],
         "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "256GB", "Battery": "6000mAh", "Camera": "50MP Hasselblad", "Display": "6.82\" QHD+", "Processor": "Snapdragon 8 Elite"}),
        ("OnePlus 13R 128GB", "OnePlus", 42999, 4.6, 11300,
         ["5G Support", "Fast Charging", "AMOLED Display", "Gaming Processor"],
         "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "128GB", "Battery": "5500mAh", "Camera": "50MP", "Display": "6.78\" AMOLED", "Processor": "Snapdragon 8 Gen 2"}),
        ("OnePlus Nord 4 256GB", "OnePlus", 35999, 4.5, 8900,
         ["5G Support", "Fast Charging", "AMOLED Display", "Metal Unibody"],
         "https://images.unsplash.com/photo-1606220838315-056192d5e927?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5500mAh", "Camera": "50MP", "Display": "6.74\" AMOLED", "Processor": "Snapdragon 7+ Gen 3"}),
        ("OnePlus Nord CE4 Lite 256GB", "OnePlus", 20999, 4.3, 6700,
         ["5G Support", "Budget Friendly", "Fast Charging", "Long Battery Backup"],
         "https://images.unsplash.com/photo-1567581935884-3349723552ca?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "256GB", "Battery": "5500mAh", "Camera": "50MP", "Display": "6.67\" FHD+", "Processor": "Snapdragon 695"}),
        ("Xiaomi 14 256GB", "Xiaomi", 71999, 4.6, 9800,
         ["5G Support", "AI Camera", "Fast Charging", "AMOLED Display", "Leica Optics"],
         "https://images.unsplash.com/photo-1574944985070-8f3ebc6b79d2?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "4610mAh", "Camera": "50MP Leica", "Display": "6.36\" LTPO AMOLED", "Processor": "Snapdragon 8 Gen 3"}),
        ("Redmi Note 13 Pro+ 256GB", "Xiaomi", 31999, 4.4, 13400,
         ["5G Support", "Fast Charging", "AI Camera", "IP68 Waterproof"],
         "https://images.unsplash.com/photo-1585386959984-a4155224a1ad?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5000mAh", "Camera": "200MP", "Display": "6.67\" AMOLED", "Processor": "Dimensity 7200 Ultra"}),
        ("Redmi Note 13 Pro 256GB", "Xiaomi", 22999, 4.4, 18200,
         ["5G Support", "AI Camera", "Made in India", "AMOLED Display"],
         "https://images.unsplash.com/photo-1551355738-1875b9b7f8a3?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "256GB", "Battery": "5100mAh", "Camera": "200MP", "Display": "6.67\" AMOLED", "Processor": "Snapdragon 7s Gen 2"}),
        ("Redmi Note 13 5G 128GB", "Xiaomi", 15999, 4.3, 21500,
         ["5G Support", "Budget Friendly", "Made in India", "Long Battery Backup"],
         "https://images.unsplash.com/photo-1480694313141-fce5e697ee25?w=500&h=360&fit=crop&q=80",
         {"RAM": "6GB", "Storage": "128GB", "Battery": "5000mAh", "Camera": "108MP", "Display": "6.67\" FHD+", "Processor": "Snapdragon 695"}),
        ("Realme GT 6 256GB", "Realme", 39999, 4.5, 8700,
         ["5G Support", "Gaming Processor", "Fast Charging", "AMOLED Display"],
         "https://images.unsplash.com/photo-1555664424-778a1e5e1b48?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5500mAh", "Camera": "50MP", "Display": "6.78\" LTPO AMOLED", "Processor": "Snapdragon 8s Gen 3"}),
        ("Realme 12 Pro+ 256GB", "Realme", 27999, 4.4, 9200,
         ["5G Support", "AI Camera", "Fast Charging", "Periscope Zoom"],
         "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5000mAh", "Camera": "50MP Periscope", "Display": "6.7\" AMOLED", "Processor": "Snapdragon 7s Gen 2"}),
        ("Vivo V30 Pro 256GB", "Vivo", 38999, 4.5, 7800,
         ["5G Support", "AI Camera", "AMOLED Display", "Fast Charging", "Zeiss Optics"],
         "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5000mAh", "Camera": "50MP Zeiss", "Display": "6.78\" AMOLED", "Processor": "Dimensity 8200"}),
        ("OPPO Reno 12 Pro 256GB", "Oppo", 36999, 4.4, 6800,
         ["5G Support", "AI Camera", "Fast Charging", "AMOLED Display"],
         "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5000mAh", "Camera": "50MP AI", "Display": "6.7\" LTPO AMOLED", "Processor": "Dimensity 7300 Energy"}),
        ("Apple iPhone 16 Pro Max 256GB", "Apple", 159900, 4.8, 22300,
         ["5G Support", "AI Camera", "Gaming Processor", "Fast Charging", "Titanium Frame"],
         "https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "256GB", "Battery": "4685mAh", "Camera": "48MP Fusion", "Display": "6.9\" Super Retina XDR", "Processor": "A18 Pro"}),
        ("Apple iPhone 16 Pro 128GB", "Apple", 119900, 4.8, 18700,
         ["5G Support", "AI Camera", "Gaming Processor", "Apple Intelligence"],
         "https://images.unsplash.com/photo-1632661674596-df8be070a5c5?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "128GB", "Battery": "3582mAh", "Camera": "48MP Fusion", "Display": "6.3\" Super Retina XDR", "Processor": "A18 Pro"}),
        ("Apple iPhone 16 128GB", "Apple", 79900, 4.7, 24500,
         ["5G Support", "AI Camera", "Fast Charging", "Apple Intelligence"],
         "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "128GB", "Battery": "3561mAh", "Camera": "48MP Fusion", "Display": "6.1\" Super Retina XDR", "Processor": "A18"}),
        ("Apple iPhone 15 128GB", "Apple", 69999, 4.7, 31200,
         ["5G Support", "AI Camera", "AMOLED Display", "Dynamic Island"],
         "https://images.unsplash.com/photo-1574944985070-8f3ebc6b79d2?w=500&h=360&fit=crop&q=80",
         {"RAM": "6GB", "Storage": "128GB", "Battery": "3877mAh", "Camera": "48MP", "Display": "6.1\" Super Retina XDR", "Processor": "A16 Bionic"}),
        ("iQOO 12 5G 256GB", "iQOO", 54999, 4.6, 11200,
         ["5G Support", "Gaming Processor", "Fast Charging", "AMOLED Display"],
         "https://images.unsplash.com/photo-1580910051074-3eb694886505?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5100mAh", "Camera": "50MP", "Display": "6.78\" AMOLED", "Processor": "Snapdragon 8 Gen 3"}),
        ("Nothing Phone 2a 256GB", "Nothing", 24999, 4.4, 9800,
         ["5G Support", "Fast Charging", "AMOLED Display", "Glyph Interface"],
         "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=500&h=360&fit=crop&q=80",
         {"RAM": "12GB", "Storage": "256GB", "Battery": "5000mAh", "Camera": "50MP", "Display": "6.7\" AMOLED", "Processor": "Dimensity 7200 Pro"}),
        ("Motorola Edge 50 Fusion 256GB", "Motorola", 21999, 4.3, 6700,
         ["5G Support", "Fast Charging", "Made in India", "IP68 Waterproof"],
         "https://images.unsplash.com/photo-1567581935884-3349723552ca?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "256GB", "Battery": "5000mAh", "Camera": "50MP", "Display": "6.7\" pOLED", "Processor": "Snapdragon 7s Gen 2"}),
    ],

    "Laptops": [
        ("HP Spectre x360 14 Intel Core Ultra 7", "HP", 164999, 4.7, 3200,
         ["Gaming Processor", "Office Productivity", "Battery Backup", "2-in-1 Convertible", "OLED Display"],
         "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "1TB SSD", "Display": "14\" 2.8K OLED", "Battery": "17hr", "Weight": "1.41kg", "GPU": "Intel Arc"}),
        ("HP Omen 16 RTX 4070 i9", "HP", 149999, 4.6, 4500,
         ["Gaming Processor", "RTX Graphics", "EMI Available", "QHD Display"],
         "https://images.unsplash.com/photo-1593640495253-23196b27a87f?w=500&h=360&fit=crop&q=80",
         {"RAM": "32GB", "Storage": "1TB SSD", "Display": "16\" QHD 165Hz", "Battery": "9hr", "Weight": "2.45kg", "GPU": "RTX 4070 8GB"}),
        ("HP Victus 16 RTX 4060 i7", "HP", 89999, 4.5, 7800,
         ["Gaming Processor", "RTX Graphics", "EMI Available", "144Hz Display"],
         "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "16.1\" FHD 144Hz", "Battery": "8hr", "Weight": "2.48kg", "GPU": "RTX 4060 8GB"}),
        ("HP Pavilion 15 Core i5 13th Gen", "HP", 54999, 4.4, 11200,
         ["Office Productivity", "Student Friendly", "Battery Backup", "Anti-Glare"],
         "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "15.6\" FHD IPS", "Battery": "8.5hr", "Weight": "1.75kg", "GPU": "Intel Iris Xe"}),
        ("Dell XPS 15 Core Ultra 9 RTX 4070", "Dell", 219999, 4.8, 2800,
         ["Gaming Processor", "RTX Graphics", "Office Productivity", "EMI Available", "OLED Display"],
         "https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?w=500&h=360&fit=crop&q=80",
         {"RAM": "32GB", "Storage": "1TB SSD", "Display": "15.6\" 3.5K OLED", "Battery": "13hr", "Weight": "1.86kg", "GPU": "RTX 4070 8GB"}),
        ("Dell Alienware m18 R2 RTX 4090", "Dell", 359999, 4.8, 1200,
         ["Gaming Processor", "RTX Graphics", "EMI Available", "QHD+ Display"],
         "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=500&h=360&fit=crop&q=80",
         {"RAM": "64GB", "Storage": "2TB SSD", "Display": "18\" QHD+ 240Hz", "Battery": "6hr", "Weight": "4.24kg", "GPU": "RTX 4090 16GB"}),
        ("Dell G15 5530 RTX 4060 i7", "Dell", 99999, 4.6, 6700,
         ["Gaming Processor", "RTX Graphics", "EMI Available", "165Hz Display"],
         "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "15.6\" FHD 165Hz", "Battery": "7hr", "Weight": "2.81kg", "GPU": "RTX 4060 8GB"}),
        ("Dell Inspiron 15 Core i5 13th Gen", "Dell", 59999, 4.4, 9800,
         ["Office Productivity", "Student Friendly", "Battery Backup"],
         "https://images.unsplash.com/photo-1484788984921-03950022c9ef?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "15.6\" FHD IPS", "Battery": "9hr", "Weight": "1.65kg", "GPU": "Intel Iris Xe"}),
        ("Lenovo Legion Pro 7i RTX 4080 i9", "Lenovo", 219999, 4.8, 3400,
         ["Gaming Processor", "RTX Graphics", "EMI Available", "Mini LED Display"],
         "https://images.unsplash.com/photo-1593640495253-23196b27a87f?w=500&h=360&fit=crop&q=80",
         {"RAM": "32GB", "Storage": "1TB SSD", "Display": "16\" QHD+ 240Hz Mini LED", "Battery": "9hr", "Weight": "2.95kg", "GPU": "RTX 4080 12GB"}),
        ("Lenovo Legion 5 Pro RTX 4070 i7", "Lenovo", 114999, 4.7, 5600,
         ["Gaming Processor", "RTX Graphics", "Battery Backup", "QHD Display"],
         "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "16\" QHD 165Hz", "Battery": "8hr", "Weight": "2.4kg", "GPU": "RTX 4070 8GB"}),
        ("Lenovo IdeaPad Gaming 3 RTX 3050 i5", "Lenovo", 62999, 4.4, 12300,
         ["Gaming Processor", "RTX Graphics", "Student Friendly", "120Hz Display"],
         "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "512GB SSD", "Display": "15.6\" FHD 120Hz", "Battery": "7hr", "Weight": "2.2kg", "GPU": "RTX 3050 4GB"}),
        ("Lenovo IdeaPad Slim 5 Core Ultra 5", "Lenovo", 57999, 4.5, 8700,
         ["Office Productivity", "Battery Backup", "Student Friendly", "OLED Display"],
         "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "14\" 2.8K OLED", "Battery": "12hr", "Weight": "1.46kg", "GPU": "Intel Arc"}),
        ("ASUS ROG Zephyrus G14 RTX 4070 Ryzen 9", "ASUS", 144999, 4.8, 4500,
         ["Gaming Processor", "RTX Graphics", "Battery Backup", "EMI Available", "OLED Display"],
         "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "1TB SSD", "Display": "14\" 2.5K OLED 120Hz", "Battery": "10hr", "Weight": "1.65kg", "GPU": "RTX 4070 8GB"}),
        ("ASUS TUF Gaming A15 RTX 4060 Ryzen 7", "ASUS", 84999, 4.6, 9800,
         ["Gaming Processor", "RTX Graphics", "Battery Backup", "144Hz Display"],
         "https://images.unsplash.com/photo-1593640495253-23196b27a87f?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "15.6\" FHD 144Hz", "Battery": "9hr", "Weight": "2.2kg", "GPU": "RTX 4060 8GB"}),
        ("ASUS VivoBook 16 OLED Core i5", "ASUS", 59999, 4.5, 8200,
         ["Office Productivity", "Student Friendly", "Battery Backup", "OLED Display"],
         "https://images.unsplash.com/photo-1484788984921-03950022c9ef?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "16\" 3.2K OLED", "Battery": "10hr", "Weight": "1.88kg", "GPU": "Intel Iris Xe"}),
        ("ASUS ZenBook 14 OLED Core Ultra 7", "ASUS", 89999, 4.6, 5600,
         ["Office Productivity", "Battery Backup", "EMI Available", "OLED Display"],
         "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "1TB SSD", "Display": "14\" 2.8K OLED", "Battery": "12hr", "Weight": "1.2kg", "GPU": "Intel Arc"}),
        ("Acer Predator Helios 16 RTX 4070 i7", "Acer", 119999, 4.6, 4800,
         ["Gaming Processor", "RTX Graphics", "EMI Available", "Mini LED Display"],
         "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "1TB SSD", "Display": "16\" WQXGA 240Hz Mini LED", "Battery": "7hr", "Weight": "2.7kg", "GPU": "RTX 4070 8GB"}),
        ("Acer Nitro V 15 RTX 4050 i5", "Acer", 64999, 4.4, 10800,
         ["Gaming Processor", "RTX Graphics", "Student Friendly", "144Hz Display"],
         "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "512GB SSD", "Display": "15.6\" FHD 144Hz", "Battery": "8hr", "Weight": "2.2kg", "GPU": "RTX 4050 6GB"}),
        ("Apple MacBook Pro 16 M4 Pro", "Apple", 249900, 4.9, 8700,
         ["Gaming Processor", "Battery Backup", "Office Productivity", "EMI Available", "Liquid Retina XDR"],
         "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500&h=360&fit=crop&q=80",
         {"RAM": "24GB", "Storage": "512GB SSD", "Display": "16.2\" Liquid Retina XDR", "Battery": "22hr", "Weight": "2.14kg", "GPU": "M4 Pro 20-core"}),
        ("Apple MacBook Pro 14 M4", "Apple", 169900, 4.9, 12300,
         ["Gaming Processor", "Battery Backup", "Office Productivity", "Apple Intelligence"],
         "https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "14.2\" Liquid Retina XDR", "Battery": "24hr", "Weight": "1.55kg", "GPU": "M4 10-core"}),
        ("Apple MacBook Air 15 M3", "Apple", 134900, 4.8, 18700,
         ["Battery Backup", "Student Friendly", "Office Productivity", "Fanless Design"],
         "https://images.unsplash.com/photo-1484788984921-03950022c9ef?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "256GB SSD", "Display": "15.3\" Liquid Retina", "Battery": "18hr", "Weight": "1.51kg", "GPU": "M3 10-core"}),
        ("Apple MacBook Air 13 M3", "Apple", 114900, 4.8, 24500,
         ["Battery Backup", "Student Friendly", "Budget Friendly", "Apple Intelligence"],
         "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=360&fit=crop&q=80",
         {"RAM": "8GB", "Storage": "256GB SSD", "Display": "13.6\" Liquid Retina", "Battery": "18hr", "Weight": "1.24kg", "GPU": "M3 10-core"}),
        ("MSI Raider GE78 HX RTX 4090 i9", "MSI", 349999, 4.7, 1800,
         ["Gaming Processor", "RTX Graphics", "EMI Available", "4K Display"],
         "https://images.unsplash.com/photo-1593640495253-23196b27a87f?w=500&h=360&fit=crop&q=80",
         {"RAM": "64GB", "Storage": "2TB SSD", "Display": "17.3\" UHD 144Hz", "Battery": "7hr", "Weight": "3.1kg", "GPU": "RTX 4090 16GB"}),
        ("MSI Thin A15 RTX 4060 Ryzen 7", "MSI", 79999, 4.5, 6700,
         ["Gaming Processor", "RTX Graphics", "Student Friendly", "144Hz Display"],
         "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=500&h=360&fit=crop&q=80",
         {"RAM": "16GB", "Storage": "512GB SSD", "Display": "15.6\" FHD 144Hz", "Battery": "8hr", "Weight": "1.86kg", "GPU": "RTX 4060 8GB"}),
    ],

    "Earbuds": [
        ("boAt Airdopes 141 ANC", "Boat", 1299, 4.1, 45600,
         ["Active Noise Cancellation", "Deep Bass", "Made in India", "42hr Playtime"],
         "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=360&fit=crop&q=80",
         {"Driver": "6mm", "Battery": "42hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.3", "Water": "IPX4", "Latency": "40ms"}),
        ("boAt Airdopes 181 ANC TWS", "Boat", 1799, 4.2, 38900,
         ["Active Noise Cancellation", "Deep Bass", "Made in India", "BEAST Mode"],
         "https://images.unsplash.com/photo-1631176093617-5c007a7b6b44?w=500&h=360&fit=crop&q=80",
         {"Driver": "10mm", "Battery": "32hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.3", "Water": "IPX4", "Latency": "45ms"}),
        ("Noise Buds VS104 Pro", "Noise", 1299, 4.1, 28700,
         ["Active Noise Cancellation", "Deep Bass", "Made in India"],
         "https://images.unsplash.com/photo-1606220838315-056192d5e927?w=500&h=360&fit=crop&q=80",
         {"Driver": "12mm", "Battery": "38hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.3", "Water": "IPX5", "Latency": "50ms"}),
        ("OnePlus Buds 3 Pro", "OnePlus", 7999, 4.5, 18700,
         ["Active Noise Cancellation", "Deep Bass", "Fast Charging", "LDAC Hi-Res"],
         "https://images.unsplash.com/photo-1668489049834-c4f1c1f9e42c?w=500&h=360&fit=crop&q=80",
         {"Driver": "11mm+6mm hybrid", "Battery": "43hr total", "ANC": "Yes -49dB", "Connectivity": "Bluetooth 5.4", "Water": "IP55", "Latency": "94ms"}),
        ("OnePlus Buds 3", "OnePlus", 4999, 4.4, 24500,
         ["Active Noise Cancellation", "Deep Bass", "Long Battery Backup"],
         "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=360&fit=crop&q=80",
         {"Driver": "10.4mm", "Battery": "44hr total", "ANC": "Yes -49dB", "Connectivity": "Bluetooth 5.3", "Water": "IP55", "Latency": "120ms"}),
        ("OnePlus Nord Buds 2r", "OnePlus", 2299, 4.2, 31200,
         ["Deep Bass", "Long Battery Backup", "Made in India"],
         "https://images.unsplash.com/photo-1650455310266-a3b7da90f00f?w=500&h=360&fit=crop&q=80",
         {"Driver": "12.4mm", "Battery": "38hr total", "ANC": "No", "Connectivity": "Bluetooth 5.3", "Water": "IP55", "Latency": "94ms"}),
        ("Samsung Galaxy Buds3 Pro", "Samsung", 17999, 4.6, 12300,
         ["Active Noise Cancellation", "Deep Bass", "Fast Charging", "Hi-Fi Audio"],
         "https://images.unsplash.com/photo-1631176093617-5c007a7b6b44?w=500&h=360&fit=crop&q=80",
         {"Driver": "Planar Magnet", "Battery": "30hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.4", "Water": "IPX7", "Latency": "60ms"}),
        ("Samsung Galaxy Buds3", "Samsung", 11999, 4.5, 9800,
         ["Active Noise Cancellation", "Deep Bass", "Open-ear Design"],
         "https://images.unsplash.com/photo-1606220838315-056192d5e927?w=500&h=360&fit=crop&q=80",
         {"Driver": "Planar Magnet", "Battery": "30hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.4", "Water": "IPX7", "Latency": "60ms"}),
        ("Samsung Galaxy Buds FE", "Samsung", 5999, 4.3, 14500,
         ["Active Noise Cancellation", "Deep Bass", "Long Battery Backup"],
         "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=360&fit=crop&q=80",
         {"Driver": "8.5mm", "Battery": "30hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.2", "Water": "IPX2", "Latency": "120ms"}),
        ("Sony WF-1000XM5", "Sony", 19990, 4.7, 15600,
         ["Active Noise Cancellation", "Deep Bass", "Long Battery Backup", "LDAC Hi-Res"],
         "https://images.unsplash.com/photo-1668489049834-c4f1c1f9e42c?w=500&h=360&fit=crop&q=80",
         {"Driver": "8.4mm", "Battery": "36hr total", "ANC": "Yes (Industry Best)", "Connectivity": "Bluetooth 5.3", "Water": "IPX4", "Latency": "low latency mode"}),
        ("Sony WF-C700N", "Sony", 8990, 4.5, 11200,
         ["Active Noise Cancellation", "Deep Bass", "Compact Design"],
         "https://images.unsplash.com/photo-1650455310266-a3b7da90f00f?w=500&h=360&fit=crop&q=80",
         {"Driver": "5mm", "Battery": "35hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.2", "Water": "IPX4", "Latency": "Standard"}),
        ("Realme Buds Air 6 Pro", "Realme", 3999, 4.3, 18900,
         ["Active Noise Cancellation", "Deep Bass", "Fast Charging", "LDAC"],
         "https://images.unsplash.com/photo-1631176093617-5c007a7b6b44?w=500&h=360&fit=crop&q=80",
         {"Driver": "12.4mm", "Battery": "35hr total", "ANC": "Yes -50dB", "Connectivity": "Bluetooth 5.4", "Water": "IP54", "Latency": "45ms"}),
        ("Nothing Ear", "Nothing", 8299, 4.5, 19800,
         ["Active Noise Cancellation", "Deep Bass", "Fast Charging", "ChatGPT Integration"],
         "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=360&fit=crop&q=80",
         {"Driver": "11.6mm", "Battery": "42hr total", "ANC": "Yes -45dB", "Connectivity": "Bluetooth 5.3", "Water": "IP54", "Latency": "45ms"}),
        ("Nothing CMF Buds Pro 2", "Nothing", 3499, 4.3, 14700,
         ["Active Noise Cancellation", "Deep Bass", "Smart Dial"],
         "https://images.unsplash.com/photo-1606220838315-056192d5e927?w=500&h=360&fit=crop&q=80",
         {"Driver": "11mm", "Battery": "43hr total", "ANC": "Yes -50dB", "Connectivity": "Bluetooth 5.3", "Water": "IP54", "Latency": "45ms"}),
        ("Apple AirPods Pro 2nd Gen", "Apple", 24900, 4.7, 28900,
         ["Active Noise Cancellation", "Deep Bass", "Fast Charging", "Adaptive Audio"],
         "https://images.unsplash.com/photo-1668489049834-c4f1c1f9e42c?w=500&h=360&fit=crop&q=80",
         {"Driver": "Custom Apple", "Battery": "30hr total", "ANC": "Yes (Adaptive)", "Connectivity": "Bluetooth 5.3", "Water": "IP68", "Latency": "Ultra-low"}),
        ("Apple AirPods 4 ANC", "Apple", 19900, 4.6, 22300,
         ["Active Noise Cancellation", "Long Battery Backup", "Open-ear Comfort"],
         "https://images.unsplash.com/photo-1650455310266-a3b7da90f00f?w=500&h=360&fit=crop&q=80",
         {"Driver": "Custom Apple", "Battery": "30hr total", "ANC": "Yes", "Connectivity": "Bluetooth 5.3", "Water": "IP54", "Latency": "Ultra-low"}),
        ("Bose QuietComfort Earbuds II", "Bose", 23999, 4.7, 9800,
         ["Active Noise Cancellation", "Deep Bass", "CustomTune Technology"],
         "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=360&fit=crop&q=80",
         {"Driver": "Custom Bose", "Battery": "36hr total", "ANC": "Yes (CustomTune)", "Connectivity": "Bluetooth 5.3", "Water": "IPX4", "Latency": "Standard"}),
        ("Sennheiser MOMENTUM True Wireless 4", "Sennheiser", 24999, 4.7, 6700,
         ["Active Noise Cancellation", "Deep Bass", "Long Battery Backup", "aptX Lossless"],
         "https://images.unsplash.com/photo-1631176093617-5c007a7b6b44?w=500&h=360&fit=crop&q=80",
         {"Driver": "7mm TrueResponse", "Battery": "30hr total", "ANC": "Yes -26dB", "Connectivity": "Bluetooth 5.4", "Water": "IPX4", "Latency": "aptX Low Latency"}),
        ("JBL Tune Buds", "JBL", 5999, 4.3, 13400,
         ["Active Noise Cancellation", "Deep Bass", "Long Battery Backup"],
         "https://images.unsplash.com/photo-1606220838315-056192d5e927?w=500&h=360&fit=crop&q=80",
         {"Driver": "10mm", "Battery": "48hr total", "ANC": "Yes -35dB", "Connectivity": "Bluetooth 5.3", "Water": "IP54", "Latency": "Low Latency"}),
    ],

    "Smart Watches": [
        ("Noise ColorFit Pro 5", "Noise", 2499, 4.2, 34500,
         ["Health Tracking", "Bluetooth Calling", "Made in India", "120 Sports Modes"],
         "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=360&fit=crop&q=80",
         {"Display": "1.85\" AMOLED", "Battery": "7 days", "SpO2": "Yes", "GPS": "No", "Water": "IP68", "Calling": "Yes"}),
        ("Noise ColorFit Ultra 3", "Noise", 3499, 4.3, 28700,
         ["Health Tracking", "AMOLED Display", "Bluetooth Calling", "Made in India"],
         "https://images.unsplash.com/photo-1617625802912-cde586faf331?w=500&h=360&fit=crop&q=80",
         {"Display": "2.01\" AMOLED", "Battery": "7 days", "SpO2": "Yes", "GPS": "No", "Water": "IP68", "Calling": "Yes"}),
        ("boAt Wave Call 3", "Boat", 1999, 4.1, 29800,
         ["Health Tracking", "Bluetooth Calling", "Made in India"],
         "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500&h=360&fit=crop&q=80",
         {"Display": "1.83\" LCD", "Battery": "7 days", "SpO2": "Yes", "GPS": "No", "Water": "IP67", "Calling": "Yes"}),
        ("boAt Lunar Connect Pro", "Boat", 3499, 4.2, 22400,
         ["Health Tracking", "AMOLED Display", "Made in India", "Bluetooth Calling"],
         "https://images.unsplash.com/photo-1544117519-31a4b719223d?w=500&h=360&fit=crop&q=80",
         {"Display": "1.96\" AMOLED", "Battery": "7 days", "SpO2": "Yes", "GPS": "No", "Water": "IP68", "Calling": "Yes"}),
        ("Samsung Galaxy Watch 7 44mm", "Samsung", 32999, 4.6, 11200,
         ["Health Tracking", "AMOLED Display", "Fast Charging", "ECG & Blood Pressure"],
         "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=360&fit=crop&q=80",
         {"Display": "1.5\" Super AMOLED", "Battery": "40hr", "SpO2": "Yes", "GPS": "Yes", "Water": "5ATM+IP68", "Calling": "LTE Available"}),
        ("Samsung Galaxy Watch 7 40mm", "Samsung", 27999, 4.6, 9800,
         ["Health Tracking", "AMOLED Display", "Fast Charging", "Sleep Analysis"],
         "https://images.unsplash.com/photo-1434494878577-86c23bcb06b9?w=500&h=360&fit=crop&q=80",
         {"Display": "1.3\" Super AMOLED", "Battery": "40hr", "SpO2": "Yes", "GPS": "Yes", "Water": "5ATM+IP68", "Calling": "LTE Available"}),
        ("Samsung Galaxy Watch FE", "Samsung", 19999, 4.5, 14500,
         ["Health Tracking", "AMOLED Display", "Bluetooth Calling", "40hr Battery"],
         "https://images.unsplash.com/photo-1617625802912-cde586faf331?w=500&h=360&fit=crop&q=80",
         {"Display": "1.2\" Super AMOLED", "Battery": "40hr", "SpO2": "Yes", "GPS": "Yes", "Water": "5ATM+IP68", "Calling": "Yes"}),
        ("Samsung Galaxy Watch Ultra", "Samsung", 59999, 4.7, 7800,
         ["Health Tracking", "AMOLED Display", "Fast Charging", "10ATM Water Resistance"],
         "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500&h=360&fit=crop&q=80",
         {"Display": "1.47\" Super AMOLED", "Battery": "60hr", "SpO2": "Yes", "GPS": "Yes", "Water": "10ATM+MIL-STD-810H", "Calling": "LTE Available"}),
        ("Apple Watch Series 10 46mm", "Apple", 46900, 4.8, 22300,
         ["Health Tracking", "AMOLED Display", "Fast Charging", "Crash Detection"],
         "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=360&fit=crop&q=80",
         {"Display": "1.96\" LTPO OLED", "Battery": "18hr", "SpO2": "Yes", "GPS": "Yes", "Water": "50M WR", "Calling": "LTE Available"}),
        ("Apple Watch Series 10 42mm", "Apple", 41900, 4.8, 18900,
         ["Health Tracking", "AMOLED Display", "Fast Charging", "watchOS 11"],
         "https://images.unsplash.com/photo-1544117519-31a4b719223d?w=500&h=360&fit=crop&q=80",
         {"Display": "1.77\" LTPO OLED", "Battery": "18hr", "SpO2": "Yes", "GPS": "Yes", "Water": "50M WR", "Calling": "LTE Available"}),
        ("Apple Watch SE 2024 44mm", "Apple", 32900, 4.7, 28700,
         ["Health Tracking", "AMOLED Display", "Crash Detection"],
         "https://images.unsplash.com/photo-1434494878577-86c23bcb06b9?w=500&h=360&fit=crop&q=80",
         {"Display": "1.78\" Retina LTPO", "Battery": "18hr", "SpO2": "No", "GPS": "Yes", "Water": "50M WR", "Calling": "LTE Available"}),
        ("Apple Watch Ultra 2", "Apple", 89900, 4.8, 11200,
         ["Health Tracking", "AMOLED Display", "Fast Charging", "60hr Battery"],
         "https://images.unsplash.com/photo-1617625802912-cde586faf331?w=500&h=360&fit=crop&q=80",
         {"Display": "1.92\" LTPO OLED", "Battery": "60hr", "SpO2": "Yes", "GPS": "Dual-frequency", "Water": "100M WR MIL-STD", "Calling": "LTE"}),
        ("Garmin Fenix 8 Sapphire Solar", "Garmin", 219999, 4.8, 4500,
         ["Health Tracking", "Long Battery Backup", "Solar Charging", "Multi-Band GPS"],
         "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500&h=360&fit=crop&q=80",
         {"Display": "1.4\" AMOLED", "Battery": "29 days", "SpO2": "Yes", "GPS": "Multi-Band", "Water": "100M", "Calling": "No"}),
        ("Garmin Venu 3", "Garmin", 44999, 4.7, 6700,
         ["Health Tracking", "AMOLED Display", "Long Battery Backup", "Body Battery"],
         "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=360&fit=crop&q=80",
         {"Display": "1.4\" AMOLED", "Battery": "14 days", "SpO2": "Yes", "GPS": "Yes", "Water": "5ATM", "Calling": "Yes"}),
        ("OnePlus Watch 2R", "OnePlus", 9999, 4.3, 12400,
         ["Health Tracking", "AMOLED Display", "Bluetooth Calling", "100hr Battery"],
         "https://images.unsplash.com/photo-1544117519-31a4b719223d?w=500&h=360&fit=crop&q=80",
         {"Display": "1.43\" AMOLED", "Battery": "100hr", "SpO2": "Yes", "GPS": "Yes", "Water": "5ATM", "Calling": "Yes"}),
        ("Fire-Boltt Phoenix Pro", "Fire-Boltt", 2999, 4.1, 31200,
         ["Health Tracking", "Bluetooth Calling", "Made in India", "Military Grade"],
         "https://images.unsplash.com/photo-1617625802912-cde586faf331?w=500&h=360&fit=crop&q=80",
         {"Display": "1.39\" AMOLED", "Battery": "7 days", "SpO2": "Yes", "GPS": "No", "Water": "IP67", "Calling": "Yes"}),
    ],

    "Home Appliances": [
        ("LG 1.5 Ton 5 Star Inverter Split AC", "LG", 44999, 4.5, 9800,
         ["Energy Efficient", "Smart Home Compatible", "Service Center Availability", "Wi-Fi Control"],
         "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=500&h=360&fit=crop&q=80",
         {"Capacity": "1.5 Ton", "Star Rating": "5 Star", "ISEER": "5.20", "Technology": "Dual Inverter", "Features": "Wi-Fi + ThinQ", "Warranty": "5yr compressor"}),
        ("LG 260L 3 Star Frost-Free Refrigerator", "LG", 28999, 4.5, 7800,
         ["Energy Efficient", "Service Center Availability", "Convertible Freezer"],
         "https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=500&h=360&fit=crop&q=80",
         {"Capacity": "260L", "Star Rating": "3 Star", "Type": "Frost-Free", "Compressor": "Inverter", "Features": "Door Cooling+", "Warranty": "10yr compressor"}),
        ("LG 7kg 5 Star Inverter Washing Machine", "LG", 29999, 4.6, 8700,
         ["Energy Efficient", "Service Center Availability", "AI Direct Drive"],
         "https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?w=500&h=360&fit=crop&q=80",
         {"Capacity": "7kg", "Star Rating": "5 Star", "Type": "Top Load", "Motor": "Inverter", "Features": "6 Motion Direct Drive", "Warranty": "10yr motor"}),
        ("Samsung 1.5 Ton 5 Star Inverter Split AC", "Samsung", 43999, 4.5, 11200,
         ["Energy Efficient", "Smart Home Compatible", "Service Center Availability", "WindFree Cooling"],
         "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=500&h=360&fit=crop&q=80",
         {"Capacity": "1.5 Ton", "Star Rating": "5 Star", "ISEER": "5.10", "Technology": "WindFree Inverter", "Features": "SmartThings", "Warranty": "5yr compressor"}),
        ("Samsung 253L 3 Star Frost-Free Refrigerator", "Samsung", 26999, 4.4, 9800,
         ["Energy Efficient", "Service Center Availability", "Digital Inverter"],
         "https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=500&h=360&fit=crop&q=80",
         {"Capacity": "253L", "Star Rating": "3 Star", "Type": "Frost-Free", "Compressor": "Digital Inverter", "Features": "All-Around Cooling", "Warranty": "20yr compressor"}),
        ("Sony Bravia 55 inch 4K Google TV", "Sony", 74990, 4.7, 15600,
         ["Smart Home Compatible", "Energy Efficient", "Service Center Availability", "Dolby Atmos"],
         "https://images.unsplash.com/photo-1593359677879-a4bb92f4834c?w=500&h=360&fit=crop&q=80",
         {"Screen": "55\" 4K HDR", "Panel": "LED", "OS": "Google TV", "Sound": "20W Dolby Atmos", "Features": "HDMI 2.1 x4", "Warranty": "1yr"}),
        ("Sony Bravia 43 inch 4K Google TV", "Sony", 49990, 4.6, 18700,
         ["Smart Home Compatible", "Energy Efficient", "TRILUMINOS Pro"],
         "https://images.unsplash.com/photo-1461151304267-38535e780c79?w=500&h=360&fit=crop&q=80",
         {"Screen": "43\" 4K HDR", "Panel": "LED", "OS": "Google TV", "Sound": "20W Dolby Audio", "Features": "HDMI 2.1 x2", "Warranty": "1yr"}),
        ("LG 55 inch 4K Smart OLED TV", "LG", 89999, 4.8, 9800,
         ["Smart Home Compatible", "Energy Efficient", "Service Center Availability", "OLED evo"],
         "https://images.unsplash.com/photo-1593359677879-a4bb92f4834c?w=500&h=360&fit=crop&q=80",
         {"Screen": "55\" 4K OLED evo", "Panel": "OLED", "OS": "webOS", "Sound": "40W Dolby Atmos", "Features": "HDMI 2.1 x4 ALLM VRR", "Warranty": "2yr panel"}),
        ("Voltas 1.5 Ton 3 Star Inverter Split AC", "Voltas", 32999, 4.3, 14500,
         ["Energy Efficient", "Service Center Availability", "Warranty Support"],
         "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=500&h=360&fit=crop&q=80",
         {"Capacity": "1.5 Ton", "Star Rating": "3 Star", "ISEER": "3.80", "Technology": "Inverter", "Features": "Multi-mode", "Warranty": "5yr compressor"}),
        ("IFB 7kg Front Load Washing Machine", "IFB", 34999, 4.6, 11200,
         ["Energy Efficient", "Service Center Availability", "Warranty Support", "Aqua Energie"],
         "https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?w=500&h=360&fit=crop&q=80",
         {"Capacity": "7kg", "Star Rating": "5 Star", "Type": "Front Load", "Motor": "BLDC", "Features": "Cradle Wash", "Warranty": "4yr comprehensive"}),
    ],

    "Kitchen Appliances": [
        ("Prestige Iris 750W Mixer Grinder 3 Jars", "Prestige", 2499, 4.3, 34500,
         ["Warranty Support", "Made in India", "Budget Friendly", "3 Jars"],
         "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500&h=360&fit=crop&q=80",
         {"Power": "750W", "Jars": "3 (1.5L+1L+0.4L)", "Speed": "3 speeds", "Motor": "Copper", "Warranty": "5yr motor, 2yr product", "Material": "SS blades"}),
        ("Philips HL7756/00 750W Mixer Grinder", "Philips", 3499, 4.4, 18700,
         ["Warranty Support", "Made in India", "Motor Protection"],
         "https://images.unsplash.com/photo-1574269909862-7e1d70bb8078?w=500&h=360&fit=crop&q=80",
         {"Power": "750W", "Jars": "3 (2L+1L+0.35L)", "Speed": "3 speeds + pulse", "Motor": "Turbo Motor", "Warranty": "2yr", "Material": "SS blades"}),
        ("Samsung 28L Convection Microwave", "Samsung", 13999, 4.4, 14500,
         ["Smart Home Compatible", "Warranty Support", "Slim Fry Technology"],
         "https://images.unsplash.com/photo-1588778272105-3e5afd6e8f09?w=500&h=360&fit=crop&q=80",
         {"Capacity": "28L", "Type": "Convection + Grill", "Power": "900W", "Features": "Slim Fry, Eco Mode", "Control": "Digital", "Warranty": "1yr"}),
        ("LG 28L All-in-One Microwave", "LG", 14999, 4.5, 11200,
         ["Smart Home Compatible", "Warranty Support", "Service Center Availability", "Diet Fry"],
         "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500&h=360&fit=crop&q=80",
         {"Capacity": "28L", "Type": "Convection + Grill + Microwave", "Power": "900W", "Features": "Diet Fry, Smart Inverter", "Control": "Knob + Digital", "Warranty": "1yr"}),
        ("Philips HD9252/90 Air Fryer 1.2 kg", "Philips", 7999, 4.5, 21400,
         ["Warranty Support", "Budget Friendly", "RapidAir Technology"],
         "https://images.unsplash.com/photo-1574269909862-7e1d70bb8078?w=500&h=360&fit=crop&q=80",
         {"Capacity": "4.1L", "Power": "1400W", "Temp Range": "80-200°C", "Features": "RapidAir, preset programs", "Timer": "60min", "Warranty": "2yr"}),
        ("Instant Pot Duo 7-in-1 6L", "Instant Pot", 8999, 4.6, 18700,
         ["Warranty Support", "Budget Friendly", "7-in-1 Cooking"],
         "https://images.unsplash.com/photo-1588778272105-3e5afd6e8f09?w=500&h=360&fit=crop&q=80",
         {"Capacity": "6L", "Modes": "7 (Pressure/Slow/Rice/Saute/Steam/Yogurt/Warmer)", "Power": "1200W", "Features": "Smart programs", "Safety": "10 mechanisms", "Warranty": "1yr"}),
        ("Prestige Popular 3L Pressure Cooker", "Prestige", 999, 4.3, 45600,
         ["Budget Friendly", "Made in India", "Warranty Support"],
         "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500&h=360&fit=crop&q=80",
         {"Capacity": "3L", "Material": "Aluminium", "Lid Type": "Gasket", "Safety": "Pressure regulator + safety plug", "Induction": "No", "Warranty": "5yr"}),
        ("Bajaj Rex 500W Mixer Grinder 3 Jars", "Bajaj", 1699, 4.1, 22400,
         ["Budget Friendly", "Made in India", "Warranty Support"],
         "https://images.unsplash.com/photo-1574269909862-7e1d70bb8078?w=500&h=360&fit=crop&q=80",
         {"Power": "500W", "Jars": "3 (1.5L+1L+0.3L)", "Speed": "3 speeds + pulse", "Motor": "Copper", "Warranty": "2yr product, 5yr motor", "Material": "SS blades"}),
        ("Morphy Richards 1.7L Illuminated Kettle", "Morphy Richards", 1899, 4.2, 19800,
         ["Budget Friendly", "Warranty Support", "360° Swivel Base"],
         "https://images.unsplash.com/photo-1588778272105-3e5afd6e8f09?w=500&h=360&fit=crop&q=80",
         {"Capacity": "1.7L", "Power": "2200W", "Material": "Stainless Steel", "Features": "Auto cut-off, Illumination", "Cord": "360° swivel", "Warranty": "2yr"}),
        ("Wonderchef Nutri-Blend 400W Mixer", "Wonderchef", 2499, 4.3, 22400,
         ["Budget Friendly", "Made in India", "3-in-1 Blending"],
         "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500&h=360&fit=crop&q=80",
         {"Power": "400W", "Jars": "3 (750ml+500ml+300ml)", "Speed": "Variable", "Motor": "DC", "Features": "Personal blending system", "Warranty": "2yr"}),
    ],

    "Gaming Accessories": [
        ("Razer DeathAdder V3 Pro Wireless", "Razer", 11999, 4.7, 8700,
         ["Ergonomic", "Low Latency", "RGB Lighting", "Focus Pro 30K DPI"],
         "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=500&h=360&fit=crop&q=80",
         {"DPI": "30,000", "Buttons": "5", "Battery": "90hr", "Connection": "HyperSpeed 2.4GHz", "Weight": "64g", "Polling": "8000Hz"}),
        ("Razer BlackWidow V4 Pro Mech Keyboard", "Razer", 19999, 4.7, 6700,
         ["RGB Lighting", "Ergonomic", "Low Latency", "Command Dial"],
         "https://images.unsplash.com/photo-1616588589676-62b3bd4ff6d2?w=500&h=360&fit=crop&q=80",
         {"Switches": "Razer Yellow/Green/Orange", "Layout": "Full-size", "Connectivity": "Wireless+USB", "RGB": "Per-key Chroma", "Media": "Multi-function dial", "Wrist Rest": "Included"}),
        ("Razer Kraken V3 Pro Wireless Headset", "Razer", 14999, 4.6, 7800,
         ["Ergonomic", "Low Latency", "7.1 Surround Sound"],
         "https://images.unsplash.com/photo-1593118247619-e2d6f056869e?w=500&h=360&fit=crop&q=80",
         {"Drivers": "50mm Razer TriForce Titanium", "Battery": "50hr", "Connection": "HyperSpeed 2.4GHz", "Surround": "THX Spatial Audio", "Mic": "HyperClear SuperWide", "Weight": "320g"}),
        ("Logitech G502 X Plus Wireless", "Logitech", 9999, 4.7, 11200,
         ["Ergonomic", "Low Latency", "RGB Lighting", "LIGHTFORCE Switches"],
         "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=500&h=360&fit=crop&q=80",
         {"DPI": "25,600", "Buttons": "13", "Battery": "130hr", "Connection": "LIGHTSPEED 2.4GHz", "Weight": "114g", "Polling": "2000Hz"}),
        ("Logitech G915 TKL Wireless Keyboard", "Logitech", 14999, 4.7, 9800,
         ["RGB Lighting", "Low Latency", "Ergonomic", "Ultra-thin"],
         "https://images.unsplash.com/photo-1616588589676-62b3bd4ff6d2?w=500&h=360&fit=crop&q=80",
         {"Switches": "GL Linear/Clicky/Tactile", "Layout": "TKL", "Connectivity": "LIGHTSPEED+Bluetooth", "RGB": "Per-key LIGHTSYNC", "Battery": "40hr", "Profile": "Ultra-low profile"}),
        ("Logitech G733 Wireless Gaming Headset", "Logitech", 12999, 4.5, 8700,
         ["RGB Lighting", "Low Latency", "7.1 Surround"],
         "https://images.unsplash.com/photo-1593118247619-e2d6f056869e?w=500&h=360&fit=crop&q=80",
         {"Drivers": "40mm Pro-G", "Battery": "29hr", "Connection": "LIGHTSPEED 2.4GHz", "Surround": "DTS Headphone:X 2.0", "Mic": "Blue VO!CE Cardioid", "Weight": "278g"}),
        ("ASUS ROG Strix Scope RX TKL Keyboard", "ASUS", 9999, 4.6, 7600,
         ["RGB Lighting", "Ergonomic", "Low Latency", "Optical Switches"],
         "https://images.unsplash.com/photo-1640955785023-1058f28b0fe7?w=500&h=360&fit=crop&q=80",
         {"Switches": "ROG RX Blue/Red Optical", "Layout": "TKL", "Connectivity": "USB Type-C", "RGB": "Aura Sync per-key", "Features": "Aluminum alloy top plate", "Wrist Rest": "Included"}),
        ("HyperX Cloud Alpha Wireless Headset", "HyperX", 12999, 4.6, 13400,
         ["Low Latency", "Ergonomic", "300hr Battery"],
         "https://images.unsplash.com/photo-1593118247619-e2d6f056869e?w=500&h=360&fit=crop&q=80",
         {"Drivers": "50mm dual chamber", "Battery": "300hr", "Connection": "2.4GHz", "Surround": "DTS:X", "Mic": "Detachable cardioid", "Weight": "335g"}),
        ("Sony DualSense Wireless Controller", "Sony", 5990, 4.7, 34500,
         ["Ergonomic", "Low Latency", "Haptic Feedback", "Adaptive Triggers"],
         "https://images.unsplash.com/photo-1640955785023-1058f28b0fe7?w=500&h=360&fit=crop&q=80",
         {"Battery": "12hr", "Connection": "Bluetooth 5.1 + USB-C", "Features": "Haptic+Adaptive Triggers", "Speaker": "Built-in", "Mic": "Built-in", "Charging": "USB-C"}),
        ("Xbox Wireless Controller Carbon Black", "Microsoft", 5490, 4.6, 28700,
         ["Ergonomic", "Low Latency", "Cross-platform"],
         "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=500&h=360&fit=crop&q=80",
         {"Battery": "AA batteries / rechargeable", "Connection": "Xbox Wireless + Bluetooth", "Features": "Textured grip, USB-C", "Compatibility": "Xbox+PC+Mobile", "Latency": "<10ms", "Warranty": "1yr"}),
        ("SteelSeries Arctis Nova Pro Wireless", "SteelSeries", 19999, 4.7, 8200,
         ["Ergonomic", "Low Latency", "Hi-Res Audio", "Dual Wireless"],
         "https://images.unsplash.com/photo-1593118247619-e2d6f056869e?w=500&h=360&fit=crop&q=80",
         {"Drivers": "40mm Hi-Res Certified", "Battery": "22hr + hot-swap", "Connection": "2.4GHz + Bluetooth", "ANC": "Active Noise Cancellation", "Mic": "Retractable ClearCast Gen2", "Surround": "360° Spatial"}),
        ("Ant Esports KM540 RGB Keyboard+Mouse", "Ant Esports", 999, 4.0, 24500,
         ["RGB Lighting", "Budget Friendly", "Low Latency", "Combo Pack"],
         "https://images.unsplash.com/photo-1616588589676-62b3bd4ff6d2?w=500&h=360&fit=crop&q=80",
         {"Switches": "Membrane", "Layout": "Full-size", "Mouse DPI": "3200", "RGB": "Yes", "Connection": "USB", "Warranty": "1yr"}),
    ],

    "Office Accessories": [
        ("Logitech MX Master 3S Wireless Mouse", "Logitech", 9999, 4.7, 18700,
         ["Ergonomic", "Wireless", "Productivity", "8K DPI Sensor"],
         "https://images.unsplash.com/photo-1547082299-de196ea013d6?w=500&h=360&fit=crop&q=80",
         {"DPI": "8,000", "Battery": "70 days", "Connection": "Bolt USB + Bluetooth", "Scroll": "MagSpeed Electromagnetic", "Devices": "3 devices", "Buttons": "7 customizable"}),
        ("Logitech MX Keys S Wireless Keyboard", "Logitech", 8999, 4.7, 14500,
         ["Ergonomic", "Wireless", "Productivity", "Smart Backlighting"],
         "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&h=360&fit=crop&q=80",
         {"Layout": "Full-size", "Battery": "10 days (lit) / 5 months (unlit)", "Connection": "Bolt + Bluetooth", "Keys": "Spherically-dished", "Devices": "3 devices", "Backlight": "Smart proximity"}),
        ("HP LaserJet Pro MFP M236d Printer", "HP", 17499, 4.5, 12300,
         ["Productivity", "Wireless", "Auto Duplex", "Fast Print"],
         "https://images.unsplash.com/photo-1612831455740-c8bdce01e06e?w=500&h=360&fit=crop&q=80",
         {"Type": "Laser Mono", "Speed": "29 ppm", "Scan": "Flatbed + ADF", "Duplex": "Yes (Auto)", "Paper": "150-sheet tray", "Connectivity": "USB + Wi-Fi"}),
        ("Canon PIXMA G3770 Ink Tank Printer", "Canon", 12499, 4.5, 15600,
         ["Productivity", "Wireless", "Ink Tank", "Low Cost per Page"],
         "https://images.unsplash.com/photo-1612831455740-c8bdce01e06e?w=500&h=360&fit=crop&q=80",
         {"Type": "Inkjet Color", "Speed": "10.8 ipm Color", "Scan": "Flatbed", "Duplex": "No", "Ink": "Megatank refillable", "Connectivity": "USB + Wi-Fi Direct"}),
        ("Dell UltraSharp 27 4K Monitor U2723D", "Dell", 62999, 4.8, 8700,
         ["Productivity", "Ergonomic", "IPS Black Panel", "USB-C 90W"],
         "https://images.unsplash.com/photo-1593640495253-23196b27a87f?w=500&h=360&fit=crop&q=80",
         {"Resolution": "4K (3840x2160)", "Panel": "IPS Black", "Refresh": "60Hz", "Ports": "USB-C 90W + DP + HDMI", "Calibration": "Factory calibrated", "Stand": "Height/Tilt/Swivel/Pivot"}),
        ("LG 27UK670-B 27 inch 4K Monitor", "LG", 34999, 4.6, 11200,
         ["Productivity", "Ergonomic", "HDR10", "USB-C"],
         "https://images.unsplash.com/photo-1547082299-de196ea013d6?w=500&h=360&fit=crop&q=80",
         {"Resolution": "4K (3840x2160)", "Panel": "IPS", "Refresh": "60Hz", "Ports": "USB-C + DP + HDMI x2", "HDR": "HDR10", "Stand": "Height/Tilt adjustable"}),
        ("Samsung 27 inch FHD IPS Monitor", "Samsung", 14999, 4.4, 22400,
         ["Productivity", "Ergonomic", "Eye Saver Mode", "FHD"],
         "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&h=360&fit=crop&q=80",
         {"Resolution": "FHD (1920x1080)", "Panel": "IPS", "Refresh": "75Hz", "Ports": "HDMI + D-Sub", "Features": "Eye Saver, Flicker Free", "Stand": "Tilt adjustable"}),
        ("Logitech C920s Pro HD Webcam", "Logitech", 5999, 4.6, 19800,
         ["Productivity", "Wireless", "1080p 30fps", "Privacy Shutter"],
         "https://images.unsplash.com/photo-1612831455740-c8bdce01e06e?w=500&h=360&fit=crop&q=80",
         {"Resolution": "1080p / 720p 60fps", "FOV": "78°", "Mic": "Dual stereo", "Focus": "Autofocus", "Connection": "USB", "Features": "Privacy shutter, RightLight 3"}),
        ("Anker 655 USB-C Hub 8-in-1", "Anker", 3999, 4.5, 24500,
         ["Productivity", "Wireless", "100W Pass-through", "Multi-port"],
         "https://images.unsplash.com/photo-1547082299-de196ea013d6?w=500&h=360&fit=crop&q=80",
         {"Ports": "HDMI 4K + 2xUSB-A + 2xUSB-C + SD + microSD + Ethernet", "Power Delivery": "100W pass-through", "Video": "4K@30Hz HDMI", "Material": "Aluminum alloy", "Cable": "30cm", "Warranty": "18 months"}),
        ("BenQ GW2480 24 inch Eye-Care Monitor", "BenQ", 15999, 4.5, 14500,
         ["Productivity", "Ergonomic", "Eye-Care Tech", "Low Blue Light"],
         "https://images.unsplash.com/photo-1593640495253-23196b27a87f?w=500&h=360&fit=crop&q=80",
         {"Resolution": "FHD (1920x1080)", "Panel": "IPS", "Refresh": "60Hz", "Ports": "HDMI + DP + VGA", "Features": "Brightness Intelligence+, Low Blue Light, Flicker-free", "Stand": "Tilt adjustable"}),
        ("Mi Monitor Light Bar 1S", "Xiaomi", 2499, 4.3, 16800,
         ["Productivity", "Eye Comfort", "Auto Dimming"],
         "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&h=360&fit=crop&q=80",
         {"Length": "37cm", "Lux": "Max 1000 lux", "Color Temp": "2700K-6500K", "Control": "Touch + Remote", "Power": "USB-C 5V/2A", "Features": "Anti-glare, No screen reflection"}),
    ],
}

# ─── Fallback images per category ────────────────────────────────────────────
CATEGORY_FALLBACK = {
    "Smartphones":        "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500&h=360&fit=crop&q=80",
    "Laptops":            "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=360&fit=crop&q=80",
    "Earbuds":            "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=360&fit=crop&q=80",
    "Smart Watches":      "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=360&fit=crop&q=80",
    "Home Appliances":    "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=500&h=360&fit=crop&q=80",
    "Kitchen Appliances": "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500&h=360&fit=crop&q=80",
    "Gaming Accessories": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=500&h=360&fit=crop&q=80",
    "Office Accessories": "https://images.unsplash.com/photo-1547082299-de196ea013d6?w=500&h=360&fit=crop&q=80",
}

# ─── Trend & Market Intelligence ─────────────────────────────────────────────
TRENDING_TAGS = {
    "Smartphones":        ["5G Support", "AI Camera", "Fast Charging"],
    "Laptops":            ["RTX Graphics", "OLED Display", "Battery Backup"],
    "Earbuds":            ["Active Noise Cancellation", "LDAC Hi-Res", "Fast Charging"],
    "Smart Watches":      ["Health Tracking", "Blood Pressure Monitoring", "Solar Charging"],
    "Home Appliances":    ["Energy Efficient", "Smart Home Compatible"],
    "Kitchen Appliances": ["Budget Friendly", "Warranty Support"],
    "Gaming Accessories": ["Low Latency", "Wireless", "RGB Lighting"],
    "Office Accessories": ["Ergonomic", "Wireless", "4K Resolution"],
}

BRAND_TRUST_SCORE = {
    "Apple": 98, "Samsung": 94, "Sony": 93, "Dell": 92, "HP": 90,
    "Lenovo": 89, "ASUS": 88, "OnePlus": 87, "Bose": 90, "Garmin": 91,
    "Razer": 88, "Logitech": 92, "LG": 89, "Xiaomi": 82, "Nothing": 80,
    "Realme": 76, "Vivo": 75, "Oppo": 75, "IFB": 83, "Prestige": 85,
    "Philips": 87, "Boat": 72, "Noise": 70, "Fire-Boltt": 65,
    "JBL": 85, "Sennheiser": 90, "HyperX": 85, "SteelSeries": 86,
    "Microsoft": 91, "Canon": 89, "BenQ": 84, "Anker": 83,
    "Motorola": 80, "iQOO": 81, "MSI": 85, "Acer": 80, "Voltas": 78,
    "Bajaj": 74, "Morphy Richards": 79, "Wonderchef": 73, "Instant Pot": 82,
}

CATEGORY_MARKET_SHARE = {
    "Smartphones": {"Samsung": 28, "Apple": 18, "Xiaomi": 16, "Realme": 12, "Vivo": 11, "Others": 15},
    "Laptops": {"HP": 22, "Dell": 19, "Lenovo": 18, "ASUS": 14, "Apple": 10, "Others": 17},
    "Earbuds": {"Boat": 32, "Noise": 15, "Samsung": 10, "Apple": 8, "Others": 35},
}


def get_products(n: int = 5000) -> pd.DataFrame:
    """
    Build a realistic catalog from curated base products.
    Augments with variants to reach n entries.
    Every product includes a guaranteed product-specific online image URL and full specs.
    """
    rng = random.Random(42)

    base_rows = []
    for cat, items in REAL_PRODUCTS.items():
        for item in items:
            name, brand, price, rating, reviews, tags, image_url, specs = item
            stock = rng.randint(8, 450)
            base_rows.append({
                "_name": name, "_brand": brand, "_price": price,
                "_rating": rating, "_reviews": reviews, "_tags": tags,
                "_cat": cat, "_image_url": image_url,
                "_stock": stock, "_specs": specs,
            })

    suffixes = ["(2024 Edition)", "(Renewed)", "(Bundle Pack)", "(Open Box)", "(Limited Edition)"]
    base_count = len(base_rows)
    while len(base_rows) < n:
        src = rng.choice(base_rows[:base_count])
        price_jitter = rng.uniform(0.88, 1.08)
        rating_jitter = rng.uniform(-0.2, 0.15)
        rev_jitter = rng.uniform(0.4, 1.6)
        new_price = max(299, int(src["_price"] * price_jitter / 100) * 100)
        new_rating = round(min(5.0, max(3.0, src["_rating"] + rating_jitter)), 1)
        new_reviews = max(10, int(src["_reviews"] * rev_jitter))
        base_rows.append({
            "_name": src["_name"] + " " + rng.choice(suffixes),
            "_brand": src["_brand"], "_price": new_price,
            "_rating": new_rating, "_reviews": new_reviews,
            "_tags": src["_tags"], "_cat": src["_cat"],
            "_image_url": src["_image_url"],
            "_stock": rng.randint(0, 400),
            "_specs": src["_specs"],
        })

    base_rows = base_rows[:n]
    rng.shuffle(base_rows)

    warranties  = ["1 Year", "2 Years", "6 Months", "3 Years", "No Warranty"]
    deliveries  = ["Tomorrow", "2-3 Days", "4-5 Days", "Within a week"]
    launched    = ["Last 30 days", "Last 3 months", "Last 6 months", "Last 1 year", "2+ years ago"]

    data = []
    for i, r in enumerate(base_rows, start=1):
        price = r["_price"]
        cat   = r["_cat"]
        brand = r["_brand"]
        emi = "Available" if price > 8000 and rng.random() > 0.2 else "Not Available"
        delivery = rng.choice(deliveries)
        warranty = rng.choice(warranties)
        stock    = r["_stock"]
        tags     = r["_tags"]
        trending_cat = TRENDING_TAGS.get(cat, [])
        is_trending  = any(t in tags for t in trending_cat)
        trust_score  = BRAND_TRUST_SCORE.get(brand, 70)

        desc = (
            f"The {r['_name']} by {brand} is engineered for "
            f"{' and '.join(tags[:3]).lower()}. "
            f"Premium build quality with reliable after-sales support across India."
        )

        data.append({
            "id": i,
            "name": r["_name"],
            "category": cat,
            "price": price,
            "rating": r["_rating"],
            "reviews": r["_reviews"],
            "stock": stock,
            "brand": brand,
            "tags": tags,
            "match_score": 0,
            "description": desc,
            "image_url": product_image_url(r["_name"], cat, brand, i),
            "fallback_image_url": fallback_category_image(cat),
            "warranty": warranty,
            "emi_status": emi,
            "delivery_estimate": delivery,
            "specs": r["_specs"],
            "brand_trust_score": trust_score,
            "is_trending": is_trending,
            "launched": rng.choice(launched),
        })

    df = pd.DataFrame(data)

    df["price_segment"] = pd.cut(
        df["price"],
        bins=[0, 5000, 20000, 50000, 500000],
        labels=["Budget (<₹5K)", "Mid-Range (₹5K–20K)", "Premium (₹20K–50K)", "Luxury (>₹50K)"],
    )
    df["availability"] = df["stock"].apply(
        lambda x: "In Stock" if x > 50 else ("Low Stock" if x > 10 else "Critical Stock")
    )
    # Value-for-money score
    df["vfm_index"] = (df["rating"] / 5.0) * (1 - df["price"] / (df["price"].max() + 1)) * 100
    df["vfm_index"] = df["vfm_index"].round(1)

    return df


def get_kpis(df: pd.DataFrame) -> dict:
    in_stock_pct = round(len(df[df["stock"] > 10]) / len(df) * 100, 1)
    trending_count = int(df["is_trending"].sum()) if "is_trending" in df.columns else 0
    return {
        "total_products":  len(df),
        "avg_rating":      round(df["rating"].mean(), 2),
        "avg_price":       round(df["price"].mean(), 2),
        "median_price":    int(df["price"].median()),
        "in_stock":        int(len(df[df["stock"] > 10])),
        "in_stock_pct":    in_stock_pct,
        "top_category":    df["category"].value_counts().idxmax(),
        "avg_match":       round(df["match_score"].mean(), 1),
        "total_brands":    int(df["brand"].nunique()),
        "categories":      int(df["category"].nunique()),
        "trending_count":  trending_count,
        "emi_available":   int(len(df[df["emi_status"] == "Available"])),
    }


def get_brand_intelligence(df: pd.DataFrame) -> pd.DataFrame:
    """Returns aggregated brand intelligence for business dashboard."""
    agg = df.groupby("brand").agg(
        product_count=("id", "count"),
        avg_rating=("rating", "mean"),
        avg_price=("price", "mean"),
        total_reviews=("reviews", "sum"),
        in_stock=("stock", lambda x: (x > 10).sum()),
    ).reset_index()
    agg["trust_score"] = agg["brand"].map(BRAND_TRUST_SCORE).fillna(70)
    agg["avg_rating"] = agg["avg_rating"].round(2)
    agg["avg_price"] = agg["avg_price"].round(0).astype(int)
    return agg.sort_values("total_reviews", ascending=False)


def get_category_trends(df: pd.DataFrame) -> dict:
    """Returns category-level trend signals."""
    trends = {}
    for cat, trending in TRENDING_TAGS.items():
        cat_df = df[df["category"] == cat]
        if cat_df.empty:
            continue
        trends[cat] = {
            "hot_features": trending,
            "avg_price": int(cat_df["price"].mean()),
            "top_brand": cat_df.groupby("brand")["reviews"].sum().idxmax(),
            "avg_rating": round(cat_df["rating"].mean(), 2),
            "product_count": len(cat_df),
        }
    return trends