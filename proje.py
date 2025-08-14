import cv2
import os
import math

frames = sorted([f for f in os.listdir() if f.endswith('.jpg') or f.endswith('.png')])

frame1_listesi = []
frame2_listesi = []

# iki farkli acidan olan goruntuleri iki farkli listeye aktardik
for frame in frames:
    img = cv2.imread(frame)
    
    if img is None:
        print("goruntu bulunamadi")
        continue
   
    if "frame1" in frame:
        frame1_listesi.append((frame, img))
    if "frame2" in frame:
        frame2_listesi.append((frame, img))
   
for frames, img in frame1_listesi:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(img, (5, 5), 0)
    kenarlar = cv2.Canny(blur, 50, 150) 
    contours, _ = cv2.findContours(kenarlar, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
      
    for c in contours:
        x, y, w, h = cv2.boundingRect(c)
        oran = h / float(w) # yükseklik/genişlik oranı
        alan = cv2.contourArea(c)
        cevre = cv2.arcLength(c, True)
   
        if cevre == 0:
           continue
   
        yuvarlaklik = 4 * math.pi * (alan / (cevre * cevre))
        
        if yuvarlaklik > 0.8:
            label = "dik bardak"
        elif yuvarlaklik > 0.4 and yuvarlaklik < 0.8:
            label = "yatik bardak"
        elif yuvarlaklik < 0.4:
            label = "kup"
        else :
            label = "???"

       
        if alan > 100 and alan <1500 :  # Küçük gürültüleri dışlamak için
           cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)  # Yeşil dikdörtgen
           cv2.putText(img, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (0, 0, 255), 1)

    cv2.imshow("Dikdörtgenlerle Ayırt Edilmiş", img)
    cv2.waitKey(500)

for frames, img in frame2_listesi:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(img, (9, 9), 0)
    kenarlar = cv2.Canny(blur, 50, 150)
    contours, _ = cv2.findContours(kenarlar, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    for c in contours:
        x, y, w, h = cv2.boundingRect(c)
        oran = h / float(w)
        alan = cv2.contourArea(c)
        if oran > 0.8 and oran < 1.2:
            label = "kup"
        elif oran > 1.2:
            label = "dik bardak"
        elif oran < 0.8:
            label = "yatik bardak"
        else:
            label = "???"
         
        if alan > 100 and alan < 3500:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)  # Yeşil dikdörtgen
            cv2.putText(img, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (0, 0, 255), 1)
    
       
    cv2.imshow("Dikdörtgenlerle Ayırt Edilmiş", img)
    cv2.waitKey(500)
cv2.destroyAllWindows()