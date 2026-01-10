# a là chạy tiếp
# z là ngừng
# e là chuyển sang tiếng anh
# v là chuyển sang tiếng việt
# t là bắt đầu khởi tạo chữ
# f là tắt hoàn toàn, không thể mở lại đc nữa

# a is run
# z is stop
# e is switch to English
# v is switch to Vietnamese
# t is start typing
# f is shut down completely, cannot be reopened

import argparse
import sys
import time

import cv2
import mediapipe as mp

import os
from gtts import gTTS
from time import sleep
import pygame  # Import pygame for audio

from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from mediapipe.framework.formats import landmark_pb2
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles


# Global variables to calculate FPS
COUNTER, FPS = 0, 0
START_TIME = time.time()

dict = {
    '0': 'a',
    '1': 'b',
    '2': 'c',
    '3': 'd',
    '4': 'e',
    '5': 'g',
    '6': 'h',
    '7': 'i',
    '8': 'k',
    '9': 'l',
    '10': 'm',
    '11': 'n',
    '12': 'o',
    '13': 'p',
    '14': 'q',
    '15': 'r',
    '16': 's',
    '17': 't',
    '18': 'u',
    '19': 'v',
    '20': 'x',
    '21': 'y',
    'none':'none',
    '22': 'f',
    '23': 'j',
    '24': 'w',
    '25': 'z',
    '26': 'a',
    '27': 'b',
    '28': 'c',
    '29': 'd',
    '30': 'e',
    '31': 'g',
    '32': 'h',
    '33': 'i',
    '34': 'k',
    '35': 'l',
    '36': 'm',
    '37': 'n',
    '38': 'o',
    '39': 'p',
    '40': 'q',
    '41': 'r',
    '42': 's',
    '43': 't',
    '44': 'u',
    '45': 'v',
    '46': 'x',
    '47': 'y',
}    
A2 = {
   'as':'á',
   'af':'à',
   'aj':'ạ',
   'ar':'ả',
   'ax':'ã',
   'aa':'â',
   'aw':'ă'
}
A3 = {
   'âs':'ấ',
   'âf':'ầ',
   'âj':'ậ',
   'âx':'ẫ',
   'âr':'ẩ',
   'ăs':'ắ',
   'ăf':'ằ',
   'ăj':'ặ',
   'ăr':'ẳ',
   'ăx':'ẵ'
}
D2={'dd':'đ'}
E2={'es':'é',
   'ef':'è',
   'ej':'ẹ',
   'er':'ẻ',
   'ex':'ẽ',
   'ee':'ê'
}
E3={
   'ês':'ế',
   'êf':'ề',
   'êr':'ể',
   'êj':'ệ',
   'êx':'ễ'
}
I2={'is':'í',
   'if':'ì',
   'ir':'ỉ',
   'ij':'ị',
   'ix':'ĩ'
}
O2={'os':'ó',
   'of':'ò',
   'or':'ỏ',
   'oj':'ọ',
   'ox':'õ',
   'oo':'ô',
   'ow':'ơ',
}
O3 = {
   'ôs':'ố',
   'ôf':'ồ',
   'ôr':'ổ',
   'ôj':'ộ',
   'ôx':'ỗ',
   'ơs':'ớ',
   'ơf':'ờ',
   'ơr':'ở',
   'ơj':'ợ',
   'ơx':'ỡ'
}
U2={'us':'ú',
   'uf':'ù',
   'ur':'ủ',
   'uj':'ụ',
   'ux':'ũ',
   'uw':'ư',
}
U3 = {
   'ưs':'ứ',
   'ưf':'ừ',
   'ưx':'ữ',
   'ưr':'ử',
   'ưj':'ự'
}
Y2={'ys':'ý',
   'yf':'ỳ',
   'yr':'ỷ',
   'yx':'ỹ'
}

# --- NEW: Helper function to play sound safely ---
def play_audio(filename):
    """
    Plays an audio file using pygame.
    Does not block the main thread and does not open a window.
    """
    try:
        if os.path.exists(filename):
            # pygame plays in background by default
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()
        else:
            print(f"Warning: File {filename} not found.")
    except Exception as e:
        print(f"Audio Error: {e}")

def run(model: str, num_hands: int,
        min_hand_detection_confidence: float,
        min_hand_presence_confidence: float, min_tracking_confidence: float,
        camera_id: int, width: int, height: int) -> None:

  # --- NEW: Initialize Audio Mixer ---
  pygame.mixer.init()

  # Start capturing video input from the camera
  cap = cv2.VideoCapture(camera_id)
  cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
  cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

  a = int(1)
  b = int(2)
  count = 0
  trigger = int(0) # khởi động đánh chữ
  typing = '' # đánh chữ
  new_typing = '' # đánh chữ cho tiếng việt có dấu
  
  language_changing = int (1) # thay đổi ngôn ngữ


  dau_cau = int(0) # thực hiện chữ tiếng việt có dấu
  viet_dau2 = ['A2','D2','E2','I2','O2','U2','Y2']
  viet_dau3 = ['A3','D','E3','I','O3','U3','Y']
  viet_dau = ['a','d','e','i','o','u','y']
  viet_dau_sau = ['s','f','j','r','x','w','a','e','o','d']
  saving_word = int(0) # lưu vị trí chữ trong các list



  TheOne = int(1) # đóng mở camera




  # Visualization parameters
  row_size = 50  # pixels
  left_margin = 24  # pixels
  text_color = (0,0,0)  # black
  font_size = 1
  font_thickness = 1
  fps_avg_frame_count = 10

  # Label box parameters
  label_text_color = (0,0,0)  # white
  label_font_size = 1
  label_thickness = 2

  recognition_frame = None
  recognition_result_list = []

  def save_result(result: vision.GestureRecognizerResult,
                  unused_output_image: mp.Image, timestamp_ms: int):
      global FPS, COUNTER, START_TIME

      # Calculate the FPS
      if COUNTER % fps_avg_frame_count == 0:
          FPS = fps_avg_frame_count / (time.time() - START_TIME)
          START_TIME = time.time()

      recognition_result_list.append(result)
      COUNTER += 1

  # Initialize the gesture recognizer model
  base_options = python.BaseOptions(model_asset_path=model)
  options = vision.GestureRecognizerOptions(base_options=base_options,
                                          running_mode=vision.RunningMode.LIVE_STREAM,
                                          num_hands=num_hands,
                                          min_hand_detection_confidence=min_hand_detection_confidence,
                                          min_hand_presence_confidence=min_hand_presence_confidence,
                                          min_tracking_confidence=min_tracking_confidence,
                                          result_callback=save_result)
  recognizer = vision.GestureRecognizer.create_from_options(options)

  # Continuously capture images from the camera and run inference
  while True:
    if cv2.waitKey(25) == ord('a'):
      sleep(0.1)
      TheOne = 1
    while TheOne == 1 and cap.isOpened():
      if cv2.waitKey(25) == ord('z'):
        sleep(0.1)
        TheOne = 0

      
      success, image = cap.read()
      if not success:
        sys.exit(
            'ERROR: Unable to connect to your webcam. Please verify your webcam settings again.'
        )

      image = cv2.flip(image, 1)

      # Convert the image from BGR to RGB as required by the TFLite model.
      rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
      mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_image)

      # Run gesture recognizer using the model.
      recognizer.recognize_async(mp_image, time.time_ns() // 1_000_000)

      # Show the FPS
      fps_text = 'FPS = {:.1f}'.format(FPS)
      text_location = (left_margin, row_size)
      current_frame = image
      cv2.putText(current_frame, fps_text, text_location, cv2.FONT_HERSHEY_DUPLEX,
                  font_size, text_color, font_thickness, cv2.LINE_AA)

      if recognition_result_list:
        # Draw landmarks and write the text for each hand.
        for hand_index, hand_landmarks in enumerate(
            recognition_result_list[0].hand_landmarks):
          # Calculate the bounding box of the hand
          x_min = min([landmark.x for landmark in hand_landmarks])
          y_min = min([landmark.y for landmark in hand_landmarks])
          y_max = max([landmark.y for landmark in hand_landmarks])

          # Convert normalized coordinates to pixel values
          frame_height, frame_width = current_frame.shape[:2]
          x_min_px = int(x_min * frame_width)
          y_min_px = int(y_min * frame_height)
          y_max_px = int(y_max * frame_height)

          # Get gesture classification results
          if recognition_result_list[0].gestures:
            gesture = recognition_result_list[0].gestures[hand_index]
            category_name = gesture[0].category_name
            #print(hand_index)
            score = round(gesture[0].score, 2) 
            result_text = f'{category_name} ({score})'
            #print(category_name)

            # Compute text size
            text_size = \
            cv2.getTextSize(result_text, cv2.FONT_HERSHEY_DUPLEX, label_font_size,
                            label_thickness)[0]
            text_width, text_height = text_size

            # Calculate text position (above the hand)
            text_x = x_min_px
            text_y = y_min_px - 10  # Adjust this value as needed

            # Make sure the text is within the frame boundaries
            if text_y < 0:
              text_y = y_max_px + text_height

            # Draw the text
            cv2.putText(current_frame, result_text, (text_x, text_y),
                        cv2.FONT_HERSHEY_DUPLEX, label_font_size,
                        label_text_color, label_thickness, cv2.LINE_AA)
            


          if cv2.waitKey(25) == ord('v') and language_changing == 1:
            sleep(0.1)
            language_changing = 0
            play_audio('changing_language.mp3') # NEW audio call
            count = 0
            trigger = 0
            typing = ''
          elif cv2.waitKey(25) == ord('e') and language_changing == 0:
            sleep(0.1)
            language_changing = 1
            play_audio('thay_doi_tieng.mp3') # NEW audio call
            count = 0
            trigger = 0
            typing = ''
          if cv2.waitKey(25) == ord('t'):
            trigger = 1
            count = 0





          if a == b:
            count = count + 1
            real_word = str(category_name)
            if language_changing == 0:
              real_word = real_word + 26
          elif a != b:
            count = 0
          print (count)
          
          if count == 9: 
            print (real_word)
            play_audio(f'{real_word}.mp3') # NEW audio call
            count = 0




            if trigger == 1 and language_changing==0: # đánh chữ tiếng việt
              very_real_word = dict[real_word]
              for k in range (1):
                for i in viet_dau:
                  if very_real_word == i:
                    new_typing = new_typing + very_real_word
                    saving_word = viet_dau.index(i)
              for p in viet_dau_sau:
                if very_real_word == p:
                  new_typing = new_typing + very_real_word
              if dau_cau == 1 and len(new_typing) >=2:
                new_typing = new_typing + very_real_word
                new_typing = viet_dau2[saving_word][new_typing]
              if dau_cau == 0:
                typing = typing + very_real_word
            elif trigger == 1 and language_changing==1: # đánh chữ tiếng anh
              very_real_word = dict[real_word]
              typing = typing + very_real_word

          a = b
          b = category_name


          #english
          if count == 10 and real_word == 'none' and trigger == 0 and language_changing == 1:
            count = 0
            trigger = 1
            play_audio('start.mp3') # NEW audio call
          #vietnamese
          elif count == 10 and real_word == 'none' and trigger == 0 and language_changing == 0:
            count = 0
            trigger = 1
            play_audio('start_vietnam.mp3') # NEW audio call


          #english
          if count == 10 and real_word == 'none' and trigger == 1 and language_changing == 1:
            count = 0
            trigger = 0
            
            play_audio('stop.mp3') # NEW audio call
            sleep(2.5)
            mytext = typing
            typing = ''
            language = 'en'
            try:
                myobj = gTTS(text=mytext, lang=language, slow=False) 
                filename = mytext + ".mp3"
                myobj.save(filename) 
                play_audio(filename) # NEW audio call
            except Exception as e:
                print("TTS Error:", e)


          #vietnamese
          elif count == 10 and real_word == 'none' and trigger == 1 and language_changing == 0:
            count = 0
            trigger = 0
            
            play_audio('stop_vietnam.mp3') # NEW audio call
            sleep(2.5)
            mytext = typing
            typing = ''
            language = 'vi'
            try:
                myobj = gTTS(text=mytext, lang=language, slow=False) 
                filename = mytext + ".mp3"
                myobj.save(filename) 
                play_audio(filename) # NEW audio call
            except Exception as e:
                print("TTS Error:", e)



          # Draw hand landmarks on the frame
          hand_landmarks_proto = landmark_pb2.NormalizedLandmarkList()
          hand_landmarks_proto.landmark.extend([
            landmark_pb2.NormalizedLandmark(x=landmark.x, y=landmark.y,
                                            z=landmark.z) for landmark in
            hand_landmarks
          ])
          mp_drawing.draw_landmarks(
            current_frame,
            hand_landmarks_proto,
            mp_hands.HAND_CONNECTIONS,
            mp_drawing_styles.get_default_hand_landmarks_style(),
            mp_drawing_styles.get_default_hand_connections_style())

        recognition_frame = current_frame
        recognition_result_list.clear()

      if recognition_frame is not None:
          cv2.imshow('recognition_frame', recognition_frame)

      # Stop the program if the ESC key is pressed.
      if cv2.waitKey(25) == ord('f'):
          recognizer.close()
          cap.release()
          cv2.destroyAllWindows()
          break

    


def main():
  parser = argparse.ArgumentParser(
      formatter_class=argparse.ArgumentDefaultsHelpFormatter)
  parser.add_argument(
      '--model',
      help='Name of gesture recognition model.',
      required=False,
      default='gesture_recognizer.task')
  parser.add_argument(
      '--numHands',
      help='Max number of hands that can be detected by the recognizer.',
      required=False,
      default=1)
  parser.add_argument(
      '--minHandDetectionConfidence',
      help='The minimum confidence score for hand detection to be considered '
           'successful.',
      required=False,
      default=0.5)
  parser.add_argument(
      '--minHandPresenceConfidence',
      help='The minimum confidence score of hand presence score in the hand '
           'landmark detection.',
      required=False,
      default=0.5)
  parser.add_argument(
      '--minTrackingConfidence',
      help='The minimum confidence score for the hand tracking to be '
           'considered successful.',
      required=False,
      default=0.5)
  parser.add_argument(
      '--cameraId', help='Id of camera.', required=False, default=0)
  parser.add_argument(
      '--frameWidth',
      help='Width of frame to capture from camera.',
      required=False,
      default=640)
  parser.add_argument(
      '--frameHeight',
      help='Height of frame to capture from camera.',
      required=False,
      default=480)
  args = parser.parse_args()

  run(args.model, int(args.numHands), args.minHandDetectionConfidence,
      args.minHandPresenceConfidence, args.minTrackingConfidence,
      int(args.cameraId), args.frameWidth, args.frameHeight)


if __name__ == '__main__':
  main()