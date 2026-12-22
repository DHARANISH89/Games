# Computer Vision Study Notes: RF-DETR & SAHI

---

## 1. RF-DETR (Roboflow Detection Transformer)

**RF-DETR** is a real-time, transformer-based computer vision model family developed by Roboflow (accepted at ICLR 2026) designed for **object detection**, **instance segmentation**, **semantic segmentation**, and **keypoint detection**. It modernizes the DETR (Detection Transformer) paradigm to achieve low-latency, edge-friendly inference without sacrificing accuracy on domain-shifted datasets.

### Core Architecture & Mechanism
* **NMS-Free Set Prediction:** Predicts object bounding boxes and classes directly as a set, eliminating dense anchor grids and post-processing **Non-Maximum Suppression (NMS)**.
* **Vision Foundation Backbone:** Pairs lightweight DETR designs with pretrained **DINOv2** vision transformer backbones (and **PE-Core-T** on ultra-compact variants), preserving strong visual priors during fine-tuning on custom domains.
* **Deformable & Windowed Attention:** Uses deformable cross-attention around reference points instead of full all-to-all spatial attention, combined with interleaved windowed and global attention in the ViT encoder to keep compute bounded.
* **Weight-Sharing NAS:** Employs Neural Architecture Search (NAS) across patch sizes, input resolutions, decoder depth, attention windows, and query token counts to optimize accuracy–latency trade-offs.

### Model Tiers & Licensing
* **Model Sizes:** Ranges from edge-focused micro tiers (**Atto, Femto, Pico, Nano**) up to **Small, Medium, Base, Large, XL, and 2XL**.
* **Supported Tasks:** Object detection (`RFDETRBase`, etc.), instance segmentation (`RF-DETR-Seg`), semantic segmentation, and pose/keypoint estimation.
* **Export Formats:** ONNX, TensorRT, OpenVINO, Core ML, TFLite, and ExecuTorch.
* **Licensing Summary:**
  * **Apache 2.0:** Core detection models (Nano through Large), instance segmentation, and keypoint checkpoints.
  * **Roboflow Platform Model License (PML 1.0):** Ultra-small/large tiers (Atto, Femto, Pico, XL, 2XL), semantic segmentation, and Pose models.

### Quick Usage Example
```python
from rfdetr import RFDETRBase

model = RFDETRBase()
detections = model.predict("image.jpg", threshold=0.5)
```

---

## 2. SAHI (Slicing Aided Hyper Inference)

**SAHI** is a model-agnostic, inference-time tiling framework designed to dramatically improve the detection of **small, dense, or distant objects** in high-resolution imagery without requiring model retraining at massive resolutions.

### How SAHI Works
1. **Image Slicing:** Divides a high-resolution image (e.g., 4K drone footage) into smaller overlapping patches (e.g., $640 \times 640$ pixels with $20\%$ overlap).
2. **Patch Inference:** Runs the underlying object detector independently on each slice so tiny objects occupy a larger relative pixel area.
3. **Full-Image Pass (Optional):** Runs inference on a resized full image in parallel so large objects spanning multiple slices are still captured cleanly.
4. **Coordinate Mapping & Merging:** Translates patch-level bounding boxes back into original global image coordinates and merges overlapping predictions using **NMS** or **NMM (Non-Maximum Merging)**.

### Key Strengths & Limitations
* **Best Use Cases:** Drone/aerial surveillance, satellite imagery, maritime/port monitoring, retail shelf auditing, and dense crowd analytics.
* **Key Trade-Offs:**
  * **Latency & Compute:** Inference time scales linearly with the number of slices ($N_{\text{slices}}$).
  * **Boundary Artifacts:** Objects cut across slice borders require sufficient overlap (typically $15\%\text{–}25\%$) and proper merging thresholds to avoid fragmented boxes.

### Quick Usage Example
```python
from sahi import AutoDetectionModel
from sahi.predict import get_sliced_prediction

detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path="yolo11n.pt",
    confidence_threshold=0.3,
    device="cuda:0",
)

result = get_sliced_prediction(
    "high_res_aerial.jpg",
    detection_model,
    slice_height=640,
    slice_width=640,
    overlap_height_ratio=0.2,
    overlap_width_ratio=0.2,
)
```

---

## 3. Side-by-Side Comparison

| Feature / Dimension | RF-DETR | SAHI |
| :--- | :--- | :--- |
| **Category** | End-to-end neural network architecture | Inference-time tiling & post-processing wrapper |
| **Primary Problem Solved** | Real-time transformer detection & strong domain transfer | Small-object recall loss in high-resolution images |
| **Post-Processing** | Built-in NMS-free set prediction | Requires NMS or NMM across overlapping tiles |
| **Inference Latency** | Fast single forward pass | Slower (multi-pass; scales with tile grid size) |
| **Training Requirement** | Trained/fine-tuned directly on target dataset | Zero retraining needed (plugs onto existing detectors) |
| **Can They Combine?** | Yes — RF-DETR can serve as the underlying detector inside a sliced inference pipeline when extreme resolution scaling is needed | Yes — works alongside convolutional or transformer detectors |

---

## 4. Quick Decision Checklist
* **Choose RF-DETR alone** when real-time FPS is critical, objects are reasonably visible at standard input resolutions ($560\text{–}1280\text{ px}$), or your domain differs heavily from COCO.
* **Add SAHI** when working with 2K/4K+ aerial, satellite, or wide-angle CCTV frames where targets are smaller than $20 \times 20$ pixels and offline or near-real-time latency is acceptable.