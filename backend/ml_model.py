import io
import base64
import os
import requests
import cv2
import numpy as np
import torch
import timm
from PIL import Image
from torchvision import transforms
from pytorch_grad_cam import GradCAMPlusPlus
from pytorch_grad_cam.utils.image import show_cam_on_image
from pytorch_grad_cam.utils.model_targets import ClassifierOutputTarget

def download_weights_if_missing():
    """Downloads weights from Hugging Face, enforcing raw file resolution."""
    os.makedirs("./model_weights", exist_ok=True)
    
    weights_files = {
        "./model_weights/ConvNeXt_best.pth": "https://huggingface.co/darshilm007/OsteoVision-Weights/blob/main/ConvNeXt_best.pth",
        "./model_weights/knee_detector.pth": "https://huggingface.co/darshilm007/OsteoVision-Weights/blob/main/knee_detector.pth"
    }
    
    for path, url in weights_files.items():
        if not os.path.exists(path):
            # Fail-safe: Auto-convert webpage URLs to raw download URLs
            raw_url = url.replace("/blob/", "/resolve/")
            print(f"Downloading from {raw_url}...")
            try:
                response = requests.get(raw_url, stream=True)
                response.raise_for_status()
                with open(path, "wb") as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                print(f"Successfully downloaded: {path}")
            except Exception as e:
                print(f"ERROR: Failed to download {path}: {e}")

class OsteoVisionModel:
    def __init__(self):
        download_weights_if_missing()
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
         
        # 1. Initialize Knee Detector Model
        print("Loading Knee Validation Detector...")
        self.detector = timm.create_model("mobilenetv3_small_100", pretrained=False, num_classes=2)
        if os.path.exists("./model_weights/knee_detector.pth"):
            self.detector.load_state_dict(torch.load(
                "./model_weights/knee_detector.pth", 
                map_location=self.device,
                weights_only=False
            ))
            self.detector.to(self.device)
            self.detector.eval()
            print("Successfully loaded knee detector weights.")
        else:
            print("WARNING: knee_detector.pth not found. Validation skipped.")
            self.detector = None

        # 2. Initialize ConvNeXt-Tiny Classifier
        print("Loading OsteoVision Classifier...")
        checkpoint = torch.load(
            "./model_weights/ConvNeXt_best.pth", 
            map_location=self.device,
            weights_only=False
        )
        
        self.classes = checkpoint.get("class_names", ["normal", "osteopenia", "osteoporosis"])
        self.model = timm.create_model("convnext_tiny.fb_in22k_ft_in1k", pretrained=False, num_classes=len(self.classes))
        state_dict = checkpoint["model_state_dict"] if "model_state_dict" in checkpoint else checkpoint
        self.model.load_state_dict(state_dict)
        self.model.to(self.device)
        self.model.eval()
        print("Successfully loaded ConvNeXt model weights.")
        
        # 3. Exact Colab Preprocessing
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        # 4. Target Layer (Stage 3)
        self.target_layer = self.model.stages[3].blocks[-1]

    def predict(self, image_bytes: bytes) -> dict:
        pil_image_orig = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        orig_w, orig_h = pil_image_orig.size
        
        pil_image_224 = pil_image_orig.resize((224, 224))
        input_tensor = self.transform(pil_image_224).unsqueeze(0).to(self.device)
        
        if self.detector is not None:
            with torch.no_grad():
                detector_outputs = self.detector(input_tensor)
                detector_probs = torch.softmax(detector_outputs, dim=1)
                predicted_detector_idx = detector_outputs.argmax(dim=1).item()
                detector_confidence = float(detector_probs[0, predicted_detector_idx].item() * 100)
            
            if predicted_detector_idx == 1 and detector_confidence > 70.0:
                raise ValueError("The uploaded image does not appear to be a valid knee radiograph...")

        with torch.no_grad():
            outputs = self.model(input_tensor)
            probabilities = torch.softmax(outputs, dim=1)
            predicted_idx = outputs.argmax(dim=1).item()
            
        predicted_class = self.classes[predicted_idx]
        confidence_pct = float(round(probabilities[0, predicted_idx].item() * 100, 2))
        
        targets = [ClassifierOutputTarget(predicted_idx)]
        with GradCAMPlusPlus(model=self.model, target_layers=[self.target_layer]) as cam:
            grayscale_cam_224 = cam(input_tensor=input_tensor, targets=targets, aug_smooth=False)[0]
        
        grayscale_cam_orig = cv2.resize(grayscale_cam_224, (orig_w, orig_h))
        rgb_original = np.asarray(pil_image_orig).astype(np.float32) / 255.0
        visualization = show_cam_on_image(rgb_original, grayscale_cam_orig, use_rgb=True)
        
        heatmap_pil = Image.fromarray(visualization)
        buffered = io.BytesIO()
        heatmap_pil.save(buffered, format="JPEG", quality=100)
        heatmap_base64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        probs_dict = {
            self.classes[i].lower(): float(round(probabilities[0, i].item() * 100, 2))
            for i in range(len(self.classes))
        }

        return {
            "prediction": predicted_class,
            "confidence": confidence_pct,
            "class_probabilities": probs_dict,
            "heatmap_base64": heatmap_base64
        }