import cv2

# Open the default webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ULTRON: Unable to access the webcam.")
    exit()

print("ULTRON: Camera activated!")
print("Press Q to close the camera.")

while True:
    success, frame = camera.read()

    if not success:
        print("ULTRON: Unable to read camera frame.")
        break

    cv2.imshow("ULTRON X - Computer Vision", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

print("ULTRON: Camera deactivated.")