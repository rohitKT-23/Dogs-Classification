# 🐕 Dog Image Classifier - Usage Guide

## Overview
This script classifies a single image in two steps:
1. **First**: Checks if the image is a dog
2. **Then**: If it's a dog, identifies the breed

---

## 🚀 Quick Start

### Basic Usage:
```bash
python classify_dog.py <image_path> [model]
```

### Examples:

#### 1. Classify a dog image (default VGG model):
```bash
python classify_dog.py pet_images/Golden_retriever_05182.jpg
```

**Output:**
```
============================================================
DOG IMAGE CLASSIFIER
============================================================

Loading dog breed database...
[OK] Loaded 224 dog breeds

Classifying image: pet_images/Golden_retriever_05182.jpg
Using model: VGG
Processing...

============================================================
CLASSIFICATION RESULTS
============================================================

Image: pet_images/Golden_retriever_05182.jpg
Model: VGG

Raw Classification: golden retriever

------------------------------------------------------------
[YES] This is a DOG!
[BREED] Golden Retriever
------------------------------------------------------------
```

#### 2. Classify with a specific model:
```bash
python classify_dog.py pet_images/Beagle_01125.jpg alexnet
```

#### 3. Classify a non-dog image:
```bash
python classify_dog.py pet_images/cat_01.jpg
```

**Output:**
```
------------------------------------------------------------
[NO] This is NOT a dog
  Classified as: lynx
------------------------------------------------------------
```

---

## 📋 Available Models

- **vgg** (default) - VGG16 model, good balance
- **alexnet** - AlexNet model, faster
- **resnet** - ResNet18 model, modern architecture

---

## 🎯 How It Works

### Step 1: Dog Detection
- The script loads 224 dog breed names from `dognames.txt`
- Classifies the image using the CNN model
- Checks if the classification label contains any dog breed name

### Step 2: Breed Identification
- If a dog is detected, extracts the specific breed name
- Displays the breed in a readable format

---

## 💡 Usage Examples

### Example 1: Classify a Golden Retriever
```bash
python classify_dog.py pet_images/Golden_retriever_05182.jpg
```
**Result:** `[YES] This is a DOG! [BREED] Golden Retriever`

### Example 2: Classify a Beagle with ResNet
```bash
python classify_dog.py pet_images/Beagle_01125.jpg resnet
```
**Result:** `[YES] This is a DOG! [BREED] Beagle`

### Example 3: Classify a Cat
```bash
python classify_dog.py pet_images/cat_01.jpg
```
**Result:** `[NO] This is NOT a dog`

---

## 🔧 Interactive Mode

If you run without arguments, it will ask for the image path:
```bash
python classify_dog.py
```
Then enter the image path when prompted.

---

## 📊 Output Format

The script provides:
1. **Raw Classification** - What the CNN model predicted
2. **Dog Detection** - YES/NO if it's a dog
3. **Breed** - Specific breed name (if it's a dog)

---

## ⚠️ Notes

- The script works with any image format supported by PIL (JPG, PNG, etc.)
- First run may take longer as models download automatically
- Works best with clear, well-lit images of dogs
- May misclassify similar-looking breeds

---

## 🎓 For Presentations

**Say:**
*"This script demonstrates a two-step classification process:*
1. *First, it determines if the image contains a dog*
2. *If yes, it identifies the specific breed*

*This is useful for applications like:*
- *Pet identification systems*
- *Animal shelter databases*
- *Breed recognition apps*"

---

## 📝 Quick Reference

```bash
# Basic usage
python classify_dog.py <image_path>

# With specific model
python classify_dog.py <image_path> <model>

# Interactive mode
python classify_dog.py
```

**Models:** `vgg`, `alexnet`, `resnet`

---

Enjoy classifying dog images! 🐕

