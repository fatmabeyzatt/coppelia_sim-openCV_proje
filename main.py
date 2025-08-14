import sim
import time
import numpy as np
import cv2

print("Program başlatılıyor...")
sim.simxFinish(-1)  # Önceki bağlantıları kapat
clientID = sim.simxStart('127.0.0.1', 19997, True, True, 5000, 5)

if clientID != -1:
    print("CoppeliaSim'e bağlandı.")

    err1, visionSensorHandle1 = sim.simxGetObjectHandle(clientID, 'visionSensor1', sim.simx_opmode_blocking)
    err2, visionSensorHandle2 = sim.simxGetObjectHandle(clientID, 'visionSensor2', sim.simx_opmode_blocking)

    sim.simxGetVisionSensorImage(clientID, visionSensorHandle1, 0, sim.simx_opmode_streaming)
    sim.simxGetVisionSensorImage(clientID, visionSensorHandle2, 0, sim.simx_opmode_streaming)
    time.sleep(0.1)

    for i in range(20):
        # sensor 1 goruntu al
        err1, res1, image1 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle1, 0, sim.simx_opmode_buffer)
        if err1 == sim.simx_return_ok:
            img1 = np.array(image1, dtype=np.int16)
            img1 = img1 + 128
            img1 = img1.astype(np.uint8)
            img1.resize([res1[1],res1[0],3])
            img1 = cv2.flip(img1,0)
            cv2.imwrite(f"frame1_{i}.jpg", img1)
            print(f"frame1_{i}.jpg kaydedildi.")
        else:
            print(f"Sensor1 görüntüsü alınamadı: Hata kodu {err1}")
        
        # sensor 2 goruntu al
        err2, res2, image2 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle2, 0, sim.simx_opmode_buffer)
        if err2 == sim.simx_return_ok:
            img2 = np.array(image2, dtype=np.int16)
            img2 = img2 + 128
            img2 = img2.astype(np.uint8)
            img2.resize([res2[1],res2[0],3])
            img2 = cv2.flip(img2,0)
            cv2.imwrite(f"frame2_{i}.jpg", img2)
            print(f"frame2_{i}.jpg kaydedildi.")
        else:
            print(f"Sensor2 görüntüsü alınamadı: Hata kodu {err2}")

        time.sleep(0.4)



    sim.simxFinish(clientID)
else:
    print("CoppeliaSim'e bağlanılamadı.")
