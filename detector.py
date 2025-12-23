import cv2
import mediapipe as mp
import numpy as np

EAR_THRESHOLD = 0.25
FRAME_LIMIT = 20

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]


def euclidean(p1, p2):
    return np.linalg.norm(p1 - p2)


def calculate_ear(eye_points, landmarks, frame_shape):
    h, w = frame_shape
    coords = []

    for idx in eye_points:
        x = int(landmarks.landmark[idx].x * w)
        y = int(landmarks.landmark[idx].y * h)
        coords.append(np.array([x, y]))

    ear = (
        euclidean(coords[1], coords[5]) +
        euclidean(coords[2], coords[4])
    ) / (2.0 * euclidean(coords[0], coords[3]))

    return ear


# imp fun
def detect_drowsiness():

    mp_face_mesh = mp.solutions.face_mesh
    face_mesh = mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True
    )

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return "Camera Error"

    counter = 0
    status = "Awake"

    for _ in range(60):  
        ret, frame = cap.read()
        if not ret:
            break

        h, w, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb)

        if results.multi_face_landmarks:
            face_landmarks = results.multi_face_landmarks[0]

            left_ear = calculate_ear(LEFT_EYE, face_landmarks, (h, w))
            right_ear = calculate_ear(RIGHT_EYE, face_landmarks, (h, w))
            ear = (left_ear + right_ear) / 2

            if ear < EAR_THRESHOLD:
                counter += 1
                if counter >= FRAME_LIMIT:
                    status = "Drowsy"
                    break
            else:
                counter = 0

    cap.release()
    return status
print("detector loaded")
