"""
utils.py

Helper functions and lookup tables for the face, smile, and emotion
detector.
"""

# EMOTION_COLORS: maps an emotion name (str, e.g. "happy", "sad", "angry",
# "surprise", "fear", "disgust", "neutral" — matching DeepFace/FER2013
# labels) to a BGR color tuple (B, G, R) used when drawing bounding boxes
# and text for that emotion.
# TODO: fill in one entry per emotion label, e.g. "happy": (0, 255, 0)
EMOTION_COLORS = {}

# EMOTION_FA: maps an emotion name (str) to the label/text you want
# displayed on screen for that emotion (could be the same as the key,
# or a custom display string).
# TODO: fill in one entry per emotion label, e.g. "happy": "Happy"
EMOTION_FA = {}


def draw_smiley_emoji(frame, x, y, w, h):
    """
    Draw a simple graphical smiley face onto the given frame near the
    detected face region, since OpenCV cannot render unicode emoji
    characters directly.

    Args:
        frame: The image/frame (numpy array) to draw on.
        x, y, w, h: Bounding box coordinates and size of the detected
            face, used to position and scale the smiley.

    # TODO:
    # 1. Compute a position/size for the smiley relative to (x, y, w, h)
    #    (e.g. above the face bounding box).
    # 2. Draw the face outline as a circle using cv2.circle.
    # 3. Draw two eyes as small filled circles using cv2.circle.
    # 4. Draw a smile as an arc using cv2.ellipse.
    # 5. If drawing on a separate overlay/canvas, blend it onto the main
    #    frame using cv2.addWeighted (for transparency) or direct
    #    assignment.
    """
    pass
