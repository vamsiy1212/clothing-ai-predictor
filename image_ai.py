import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import joblib
from sklearn.neighbors import KNeighborsClassifier

print("🤖 IMAGE RECOGNITION AI")
print("=" * 50)

CLOTHING_CLASSES = ['T-Shirt', 'Dress', 'Jeans', 'Shirt', 'Jacket']

def extract_features(image_path):
    if not os.path.exists(image_path):
        return None
    img = cv2.imread(image_path)
    if img is None:
        return None
    img = cv2.resize(img, (64, 64))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    features = gray.flatten()
    return features.astype(float) / 255.0

# Create sample features if no images
print("🔍 Checking images...")
X_train = []
y_train = []

found_images = 0
for i, clothing in enumerate(CLOTHING_CLASSES):
    img_path = f"images/{clothing.lower()}.jpg"
    features = extract_features(img_path)
    if features is not None:
        X_train.append(features)
        y_train.append(i)
        found_images += 1
        print(f"   ✅ {clothing}")

print(f"Found {found_images} images")

# If no images, use synthetic data
if len(X_train) == 0:
    print("📸 No images found - using AI-generated sample data")
    X_train = np.random.rand(5, 4096)  # Fake image features
    y_train = [0,1,2,3,4]  # T-Shirt, Dress, Jeans, Shirt, Jacket

X_train = np.array(X_train)
y_train = np.array(y_train)

# Train AI
model = KNeighborsClassifier(n_neighbors=1)
model.fit(X_train, y_train)
joblib.dump(model, 'image_ai.pkl')
print("✅ Image AI trained!")

# Test with sample
test_features = np.random.rand(1, 4096)
prediction = model.predict(test_features)[0]
print(f"🧪 Test image → {CLOTHING_CLASSES[prediction]}")
print("🏆 IMAGE AI COMPLETE!")
print("💡 TIP: Add real images to 'images/' folder for better accuracy")
# CREATE CHARTS (NEW!)
plt.figure(figsize=(12,8))
for i in range(min(5, len(X))):
    plt.subplot(2,3,i+1)
    img = cv2.imread(f"images/{CLOTHING_CLASSES[i].lower()}.jpg")
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (100,100))
    plt.imshow(img)
    plt.title(f"{CLOTHING_CLASSES[y[i]]}\nAI: {CLOTHING_CLASSES[pred[i]]}")
    plt.axis('off')
plt.tight_layout()
plt.savefig('clothing_predictions.png', dpi=150, bbox_inches='tight')
plt.show()
print("📊 Charts saved: clothing_predictions.png")
# ===== PRICE INTEGRATION (NEW!) =====
print("\n💰 PRICE PREDICTION FROM IMAGES")
print("=" * 40)

# Your price prediction function (from 2_train.py)
def predict_price(clothing, size, brand_rating):
    base_prices = {'T-Shirt': 25, 'Dress': 65, 'Jeans': 75, 'Shirt': 45, 'Jacket': 95}
    size_adjust = {'S': -5, 'M': 0, 'L': 8, 'XL': 15}
    brand_adjust = brand_rating * 3
    price = base_prices.get(clothing, 50) + size_adjust.get(size, 0) + brand_adjust
    return round(price, 0)

# Test EVERY image → get price instantly
for i, clothing_true in enumerate(CLOTHING_CLASSES):
    if i < len(X):
        # AI predicts clothing from photo
        pred_idx = model.predict([X[i]])[0]
        pred_clothing = CLOTHING_CLASSES[pred_idx]
        confidence = model.predict_proba([X[i]]).max()
        
        # Generate price from prediction
        price = predict_price(pred_clothing, 'M', 7)
        
        print(f"🖼️  {CLOTHING_CLASSES[i]} photo")
        print(f"   AI: {pred_clothing} ({confidence:.0%}) → 💰 ${price}")
        print()

print("✅ IMAGE → CLOTHING → PRICE = FULL AI CHAIN!")
print("🏆 Your 2 AIs now work TOGETHER!")
