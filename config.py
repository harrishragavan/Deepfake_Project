import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SECRET_KEY = "deepfake_detection_secret_2024"

DATABASE_PATH = os.path.join(BASE_DIR, "deepfake.db")

GEMINI_API_KEYS = [
    "AIzaSyBXEGyx44HEvMMP0shfXkHz4DjAgoR6ueE",
    "AIzaSyBytv3D0ZLc_v_nNK0P5F3HM9jv4Sh2SfU",
    "AIzaSyD1kSBwVRrdR2477ebOuVuxn0iOpp87fW4",
    "AIzaSyBz6DUpUxSbGMYWp1qNi6KlDAMvPuQcrgo",
    "AIzaSyAXQ136iNU7bvlXXAdrIgOT9vURN-NPUuM",
]
GEMINI_MODEL = "gemini-2.5-flash-lite"

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_EMAIL = "ayushtiwari.creatorslab@gmail.com"
SMTP_PASSWORD = "tecxbcymvxdzdtni"

IMAGE_MODEL_PATH = os.path.join(BASE_DIR, "models", "efficientvit_b0_final.pth")
VIDEO_MODEL_PATH = os.path.join(BASE_DIR, "models", "efficientvit_b0_video_best.pth")

ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png"}
ALLOWED_VIDEO_EXTENSIONS = {"mp4", "avi", "mov", "mkv"}

TEMP_FOLDER = os.path.join(BASE_DIR, "static", "temp")

IMAGE_SIZE = 224
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]
VIDEO_FRAMES = 40