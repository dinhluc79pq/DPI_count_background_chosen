import os
import cv2
import numpy as np

def mse_compare(a, b):
    diff = cv2.absdiff(a, b)
    return np.mean(diff ** 2)

def compare_top_left(img, img_base, corner_size=500, threshold=50):
    crop1 = img[:corner_size, :corner_size]
    crop2 = img_base[:corner_size, :corner_size]
    mse = mse_compare(crop1, crop2)
    return mse, mse < threshold


def scan_and_compare(base_image_path, root_folder, corner_size=500, threshold=50):
    # Load ảnh gốc
    img_base = cv2.imread(base_image_path, cv2.IMREAD_GRAYSCALE)
    if img_base is None:
        print("❌ Không đọc được ảnh gốc:", base_image_path)
        return

    print(f"Ảnh gốc: {base_image_path}")
    print(f"Duyệt thư mục: {root_folder}")
    print("-" * 50)

    matched = []
    not_matched = []

    dark_sw = 0
    dark_BC_bridge = 0
    dark_graden = 0
    dark_japan = 0
    dark_cabin = 0

    daylight_cabin = 0
    daylight_BC_brigde = 0
    daylight_graden = 0
    daylight_Koi = 0
    daylight_japan = 0

    for root, dirs, files in os.walk(root_folder):
        for file in files:
            if file.lower().endswith(".jpg"):
                full_path = os.path.join(root, file)

                img = cv2.imread(full_path, cv2.IMREAD_GRAYSCALE)
                if img is None:
                    print(f"⚠ Không đọc được file: {full_path}")
                    continue

                mse, ok = compare_top_left(img, img_base, corner_size, threshold)

                if ok:
                    dark_sw = dark_sw + 1
                else:
                    mse = int(mse*10)/10
                    if mse == 101.2:
                        daylight_cabin = daylight_cabin + 1
                    elif mse == 102.8:
                        daylight_BC_brigde = daylight_BC_brigde + 1
                    elif mse == 105.3:
                        daylight_Koi = daylight_Koi + 1
                    elif mse == 106.8:
                        daylight_graden = daylight_graden + 1
                    elif mse == 107.6:
                        daylight_japan = daylight_japan + 1
                    elif mse == 108.5:
                        dark_cabin = dark_cabin + 1
                    elif mse == 108.7:
                        dark_BC_bridge = dark_BC_bridge + 1
                    elif mse == 110.9:
                        dark_japan = dark_japan + 1
                    elif mse == 112.3:
                        dark_graden = dark_graden + 1
                    

    print("\n=== Tổng kết ===")
    print("-------- DAYLIGHT BACKGROUND ---------")
    print("1. CABIN SUN WHEEL: ", daylight_cabin)
    print("2. BAI CHAY BRIGDE: ", daylight_BC_brigde)
    print("3. KOI BRIGDE: ", daylight_Koi)
    print("4. JAPAN GRADEN: ", daylight_japan)
    print("5. GRADEN TREE: ", daylight_graden)
    print("-------- DARK BACKGROUND --------")
    print("1. CABIN SUN WHEEL: ", dark_cabin)
    print("2. BAI CHAY BRIGDE: ", dark_BC_bridge)
    print("3. SUN WHEEL: ", dark_sw)
    print("4. JAPAN GRADEN: ", dark_japan)
    print("5. GRADEN TREE: ", dark_graden)

    return matched, not_matched


# ------------------------
# Cách gọi hàm:
# ------------------------

base_image = r"D:\DPI_count_backgrounds\static\dark_wheel.jpg"
folder_to_scan = r"\\Dpiprintserver2\prints\Archive"

scan_and_compare(base_image, folder_to_scan)
