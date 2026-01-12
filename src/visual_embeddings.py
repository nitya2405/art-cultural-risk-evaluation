import torch
import torchvision.transforms as T
from torchvision.models import resnet50
from PIL import Image
import os

# Use CPU (safe and predictable)
device = "cpu"

# Load pretrained ResNet
model = resnet50(weights="DEFAULT")
model.fc = torch.nn.Identity()
model = model.to(device)
model.eval()

# Image preprocessing
transform = T.Compose([
    T.Resize((224, 224)),
    T.ToTensor(),
    T.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def extract_embedding(image_path):
    img = Image.open(image_path).convert("RGB")
    x = transform(img).unsqueeze(0).to(device)

    with torch.no_grad():
        embedding = model(x)

    return embedding.squeeze().numpy()


if __name__ == "__main__":
    # Test on one image
    image_dir = "data/images"
    images = os.listdir(image_dir)

    if not images:
        print("No images found.")
    else:
        img_path = os.path.join(image_dir, images[0])
        emb = extract_embedding(img_path)
        print("Embedding shape:", emb.shape)
