# WarehouseAI — Automated Parcel Damage Detection

An applied computer vision and full-stack web application that detects damaged vs. undamaged cardboard parcels from warehouse conveyor-belt video feeds using a custom-trained **YOLOv8** model, **OpenCV**, **FastAPI**, and **React**.

---

## Key Features
- **Custom YOLOv8 Detection:** Trained on a cleaned parcel defect dataset to classify damaged and undamaged packages in real time.
- **Video Upload & Validation Pipeline:** FastAPI backend accepts `.mp4`, `.mov`, `.avi`, and `.webm` video uploads (up to 500 MB) and processes frames using OpenCV (`cv2`).
- **Interactive Frontend:** React interface with drag-and-drop video upload and smooth GSAP animations connected directly to the inference API.
- **Dataset & Training Utilities:** Includes label verification (`check_labels.py`) and custom training scripts (`train.py`).

---

## Tech Stack
- **Machine Learning & Computer Vision:** Python, Ultralytics YOLOv8, OpenCV (`cv2`)
- **Backend:** FastAPI, Uvicorn
- **Frontend:** React, JavaScript, CSS, GSAP

---

## Key Files
- `train.py` — YOLOv8 model training script
- `check_labels.py` — Dataset annotation validation utility
- `yolov8n.pt` — Base YOLOv8 nano weights
- `test_video.mp4` — Sample conveyor-belt test footage
- `backend/` — FastAPI server handling video upload and model inference

---

## Local Setup

### 1. Clone the repository
```bash
git clone [https://github.com/SARTHAKSSS-MAKER/warehouse-damage-detection.git](https://github.com/SARTHAKSSS-MAKER/warehouse-damage-detection.git)
cd warehouse-damage-detection
```

### 2. Run the Backend (FastAPI)
```bash
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn ultralytics opencv-python python-multipart
uvicorn backend.main:app --reload
```

### 3. Run the Frontend (React)
```bash
npm install
npm run dev
```
