import cv2
import numpy as np
import os
import random

def create_synthetic_data():
    base_path = 'Train'
    classes = 5
    images_per_class = 600 # Tang so luong anh de AI hoc ky hon
    
    for i in range(classes):
        class_path = os.path.join(base_path, str(i))
        os.makedirs(class_path, exist_ok=True)
        
        print(f"Dang tao du lieu lop {i}...")
        for j in range(images_per_class):
            bg_val = random.randint(220, 255)
            img = np.ones((30, 30, 3), dtype=np.uint8) * bg_val
            
            if i == 0: # Toc do: Vong tron do, nen trang
                cv2.circle(img, (15, 15), 14, (0, 0, 255), 2)
                speed = random.choice(["20", "30", "50", "80"])
                cv2.putText(img, speed, (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1)
            elif i == 1: # Cam xe: Vong tron do, gach cheo
                cv2.circle(img, (15, 15), 14, (0, 0, 255), 2)
                cv2.line(img, (5, 5), (25, 25), (0, 0, 255), 2)
            elif i == 2: # DUONG DI BO: Phai co tam giac trang moi khong nham
                img[:] = (255, 0, 0) # Nen xanh
                pts = np.array([[15, 4], [4, 26], [26, 26]], np.int32)
                cv2.fillPoly(img, [pts], (255, 255, 255)) # Tam giac trang
                cv2.circle(img, (15, 12), 2, (0, 0, 0), -1) # Nguoi den
                cv2.line(img, (15, 14), (15, 22), (0, 0, 0), 1)
            elif i == 3: # MOT CHIEU: Mui ten trang to tren nen xanh
                img[:] = (255, 0, 0)
                cv2.arrowedLine(img, (15, 26), (15, 4), (255, 255, 255), 3, tipLength=0.5)
            elif i == 4: # DUONG HAI CHIEU: Tam giac vang vien do
                pts = np.array([[15, 4], [4, 26], [26, 26]], np.int32)
                cv2.fillPoly(img, [pts], (0, 255, 255)) # Vang
                cv2.polylines(img, [pts], True, (0, 0, 255), 2) # Vien do

            # Augmentation (Xoay, nhieu, bien dang nhe)
            angle = random.randint(-10, 10)
            M = cv2.getRotationMatrix2D((15, 15), angle, 1.0)
            img = cv2.warpAffine(img, M, (30, 30), borderValue=(bg_val, bg_val, bg_val))
            noise = np.random.randint(0, 15, (30, 30, 3), dtype='uint8')
            img = cv2.add(img, noise)
            
            cv2.imwrite(os.path.join(class_path, f'img_{j}.png'), img)

    print("Da sua lai toan bo du lieu mau.")

if __name__ == "__main__":
    create_synthetic_data()
