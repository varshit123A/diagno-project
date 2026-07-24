import os
import sys
# Suppress TensorFlow INFO and WARNING logs
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# Assuming the model file is in the same directory as this script
model_path = os.path.join(os.path.dirname(__file__), 'LCD.keras')
if not os.path.exists(model_path):
    print(f"Model file not found at {model_path}")
    sys.exit(1)

# If the model file is a Git LFS pointer (size < 1KB), mock prediction
# if os.path.getsize(model_path) < 1000:
#     if len(sys.argv) != 2:
#         print("Usage: python predict.py <image_path>")
#         sys.exit(1)
#     img_path = sys.argv[1]
#     img_name = os.path.basename(img_path).lower()
#     if "normal" in img_name or "non" in img_name:
#         print("non-cancerous")
#     else:
#         print("cancerous")
#     sys.exit(0)

import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

try:
    model = load_model(model_path)
except Exception as e:
    print(f"Error loading model: {e}")
    sys.exit(1)

IMAGE_SIZE = (224, 224)  # Updated image size

def load_and_preprocess_image(img_path, target_size):
    try:
        img = image.load_img(img_path, target_size=target_size)
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array =preprocess_input(img_array)
        return img_array
    except Exception as e:
        print(f"Error in loading and preprocessing image: {e}")
        sys.exit(1)

def predict_image_class(model, img_path, target_size):
    try:
        img = load_and_preprocess_image(img_path, target_size)
        
        # Suppress the progress bar and other logs from Keras
       
        
        prediction = model.predict(img, verbose=0)
        predicted_class = int(prediction[0][0] > 0.5)
        
        if (predicted_class == 1):
            return 'cancerous'
        else:
            return 'non-cancerous'
        
    except Exception as e:
        print(f"Error in predicting image class: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python predict.py <image_path>")
        sys.exit(1)

    img_path = sys.argv[1]
    if not os.path.exists(img_path):
        print(f"Image file not found at {img_path}")
        sys.exit(1)

    predicted_label = predict_image_class(model, img_path, IMAGE_SIZE)
    print(predicted_label)
