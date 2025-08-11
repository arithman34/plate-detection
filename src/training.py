from ultralytics import YOLO
import torch
from multiprocessing import freeze_support
import os

from config import PLATE_DETECTION_DIR, DEFAULT_WORKERS


if __name__ == '__main__':
    check = input("[Warning] This will train a YOLOv11m model on the custom dataset. Continue? (y/n): ").lower()
    if check != 'y':
        print("[Info] Operation cancelled.")
        exit()

    freeze_support()

    print("GPU Available: ", torch.cuda.is_available())
    print("GPU Name: ", torch.cuda.get_device_name(0))

    # Load a COCO-pretrained YOLO11n model
    model = YOLO("yolo11m.pt")

    # Train the model on the custom dataset
    results = model.train(
        data=os.path.join(PLATE_DETECTION_DIR, "data.yaml"), 
        epochs=100,
        imgsz=640,
        batch=-1,  # auto batch size
        device=0,
        workers=DEFAULT_WORKERS,
        name="train",
        patience=10
    )
    
    # Evaluate model performance on the validation set
    metrics = model.val()

    # Perform object detection on an image
    results = model(os.path.join(PLATE_DETECTION_DIR, "test", "images", "back_squat_5_0_jpg.rf.69a607b909b46b3e74a6373d5d95c56e.jpg"))
    results[0].show()

    # Export the model to ONNX format
    path = model.export(format="onnx")  # return path to exported model
