# import opencv
import cv2
# import cvzone library
from cvzone.FaceDetectionModule import FaceDetector

detector=FaceDetector()

cap = cv2.VideoCapture(0)

while True:
    # baca camera
    success, img = cap.read()
    # aktifkan face detecor lib
    img, bboxes = detector.findFaces(img)

    # berikan bouding box jika ada wajah terdeteksi 
    if bboxes:
        center = bboxes[0]['center']
    cv2.imshow('Face Detector', img)

    #berhenti
    if cv2.waitKey(1) == ord("q"):
        break 
