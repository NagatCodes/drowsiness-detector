# # alarm.py
# import threading
# import winsound
# import os

# ALARM_FILE = os.path.join(os.path.dirname(__file__), "alarm.wav")

# def play_alarm():
#     winsound.PlaySound(ALARM_FILE, winsound.SND_FILENAME | winsound.SND_ASYNC)

# def alarm_thread():
#     threading.Thread(target=play_alarm, daemon=True).start()


# alarm.py
import threading
import winsound
import os

ALARM_FILE = os.path.join(os.path.dirname(__file__), r"alarm.wav")

def play_alarm():
    try:
        winsound.PlaySound(ALARM_FILE, winsound.SND_FILENAME | winsound.SND_ASYNC)
        print("Alarm played")
    except Exception as e:
        print("Error playing alarm:", e)

def alarm_thread():
    threading.Thread(target=play_alarm, daemon=True).start()