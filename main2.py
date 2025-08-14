import sim
import cv2
import numpy as np
import time

print("Bağlantı kuruluyor...")
sim.simxFinish(-1)  # Önceki bağlantıları sonlandır
clientID = sim.simxStart('127.0.0.1', 19997, True, True, 5000, 5)

if clientID != -1:
    print("Bağlantı başarılı!")

    # Vision sensor handle’larını al
    err1, visionSensorHandle1 = sim.simxGetObjectHandle(clientID, 'Vision_sensor1', sim.simx_opmode_blocking)
    err2, visionSensorHandle2 = sim.simxGetObjectHandle(clientID, 'Vision_sensor2', sim.simx_opmode_blocking)

    # İlk okuma (stream başlatma)
    sim.simxGetVisionSensorImage(clientID, visionSensorHandle1, 0, sim.simx_opmode_streaming)
    sim.simxGetVisionSensorImage(clientID, visionSensorHandle2, 0, sim.simx_opmode_streaming)
    time.sleep(0.5)

    # Video kaydedici ayarları
    width, height = 256, 256  # Sensor çözünürlüğünü buraya gir
    out1 = cv2.VideoWriter('sensor1_video.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 10, (width, height))
    out2 = cv2.VideoWriter('sensor2_video.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 10, (width, height))

    for i in range(200):  # 100 frame kaydedecek
        # Sensor 1'den görüntü al
        errCode1, resolution1, image1 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle1, 0, sim.simx_opmode_buffer)
        if errCode1 == sim.simx_return_ok:
            img1 = np.array(image1, dtype=np.uint8)
            img1 = img1.reshape(resolution1[1], resolution1[0], 3)
            img1 = cv2.flip(img1, 0)
            img1 = cv2.cvtColor(img1, cv2.COLOR_RGB2BGR)
            
            if img1 is not None and img1.size > 0:
                print("img1 dolu, kayıt yapılıyor")
                out1.write(img1)
            else:
                 print("img1 boş, kayıt yapılmadı!")
            
            out1.write(img1)
            cv2.imshow('Sensor1', img1)

        # Sensor 2'den görüntü al
        errCode2, resolution2, image2 = sim.simxGetVisionSensorImage(clientID, visionSensorHandle2, 0, sim.simx_opmode_buffer)
        if errCode2 == sim.simx_return_ok:
            img2 = np.array(image2, dtype=np.uint8)
            img2 = img2.reshape(resolution2[1], resolution2[0], 3)
            img2 = cv2.flip(img2, 0)
            img2 = cv2.cvtColor(img2, cv2.COLOR_RGB2BGR)
            out2.write(img2)
            cv2.imshow('Sensor2', img2)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Kaydı ve bağlantıyı kapat
    out1.release()
    out2.release()
    cv2.destroyAllWindows()
    sim.simxFinish(clientID)
    print("Kayıt tamamlandı.")

else:
    print("Bağlantı kurulamadı.")


