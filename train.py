from ultralytics import YOLO
import torch

device = 0 if torch.cuda.is_available() else "cpu"

model = YOLO("yolov8n.pt")

model.train(
    data="dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    device=device,
    workers=2,
    project="runs",
    name="warehouse_damage_v2"
)

print("Training completed!")