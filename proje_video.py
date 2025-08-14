import cv2
import math
import sim
import numpy as np
import time

print("Program baslatiliyor...")
sim.simxFinish(-1)
clientID = sim.simxStart('127.0.0.1', 19997, True, True, 5000, 5)

if clientID != -1:
    print("coppelia sime baglandi")
    
    err1, visionSensorHandle1 = sim.simxGetObjectHandle(clientID, 'visionSensor1',
                                                       sim.simx_opmode_blocking)
    err2, visionSensorHandle2 = sim.simxGetObjectHandle(clientID, 'visionSensor2',
                                                      sim.simx_opmode_blocking)
  
    
    err1, res1, img1 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle1, 0, sim.simx_opmode_streaming)
    err2, res2, img2 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle2, 0, sim.simx_opmode_streaming)
    
    time.sleep(0.5)

  

    while True:
        # Sensor 1'den görüntü al
        err1, res1, img1 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle1, 0, sim.simx_opmode_buffer)
        if err1 == sim.simx_return_ok:
            img_np1 = np.array(img1, dtype=np.uint8)
            img_np1 = img_np1.reshape((res1[1], res1[0], 3))
            img_np1 = cv2.flip(img_np1, 0)

            gray1 = cv2.cvtColor(img_np1, cv2.COLOR_BGR2GRAY)
            blur1 = cv2.GaussianBlur(gray1, (5, 5), 0)
            kenarlar1 = cv2.Canny(blur1, 80, 120)
            contours1, _ = cv2.findContours(kenarlar1, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            for c in contours1:
                x, y, w, h = cv2.boundingRect(c)
                alan = cv2.contourArea(c)
                cevre = cv2.arcLength(c, True)
                oran = h / float(w)

                if cevre == 0 or alan == 0:
                    continue

                yuvarlaklik = 4 * math.pi * (alan / (cevre * cevre))

                if yuvarlaklik > 0.8:
                    label = "dik bardak"
                elif yuvarlaklik > 0.6 and yuvarlaklik < 0.8 and oran < 0.8:
                    label = "yatik bardak"
                else:
                    label = "kup"

                if alan > 100 and alan < 1500:
                    cv2.rectangle(img_np1, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(img_np1, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 0, 0), 1)

            cv2.imshow("Sensor 1", img_np1)

        # Sensor 2'den görüntü al
        
        err2, res2, img2 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle2, 0, sim.simx_opmode_buffer)
        if err2 == sim.simx_return_ok:
            img_np2 = np.array(img2, dtype=np.uint8)
            img_np2 = img_np2.reshape((res2[1], res2[0], 3))
            img_np2 = cv2.flip(img_np2, 0)
            
            gray2 = cv2.cvtColor(img_np2, cv2.COLOR_BGR2GRAY)
            
            _, thresh = cv2.threshold(gray2, 130, 200, cv2.THRESH_BINARY)
            blur2 = cv2.GaussianBlur(gray2, (5, 5), 0)
            kenarlar2 = cv2.Canny(blur2, 80, 120)
            contours2, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
           

            for c in contours2:
                x, y, w, h = cv2.boundingRect(c)
                oran = h / float(w)
                alan = cv2.contourArea(c)

                if oran > 0.8 and oran < 1.2:
                    label = "kup"
                elif oran >= 1.2:
                    label = "dik bardak"
                elif oran <= 0.8:
                    label = "yatik bardak"
                else:
                    label = "???"

                if alan > 100 :
                   cv2.rectangle(img_np2, (x, y), (x + w, y + h), (0, 255, 0), 2)
                   cv2.putText(img_np2, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)

            cv2.imshow("Sensor 2", img_np2)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cv2.destroyAllWindows()
    sim.simxFinish(clientID)
    
    

else:
    print("CoppeliaSim bağlantısı kurulamadı.")