from segment_anything import sam_model_registry, SamPredictor
import cv2
import numpy as np

sam_checkpoint = "models/sam_vit_h.pth"
model_type = "vit_h"

sam = sam_model_registry[model_type](checkpoint=sam_checkpoint)
predictor = SamPredictor(sam)

image = cv2.imread("images/test.jpg")
predictor.set_image(image)

input_point = np.array([[500, 500]])
input_label = np.array([1])

masks, scores, logits = predictor.predict(
    point_coords=input_point,
    point_labels=input_label,
    multimask_output=True
)

print("Masks generated:", len(masks))
