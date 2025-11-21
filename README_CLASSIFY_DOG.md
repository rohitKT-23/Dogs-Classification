# 🐕 Single Image Dog Classifier

## ✅ What's New

I've created a new script `classify_dog.py` that does exactly what you requested:

1. **First Step**: Checks if the image is a dog
2. **Second Step**: If it's a dog, identifies the breed

---

## 🎯 How to Use

### Simple Command:
```bash
python classify_dog.py <image_path>
```

### Examples:

**1. Classify a dog image:**
```bash
python classify_dog.py pet_images/Golden_retriever_05182.jpg
```

**Output:**
```
[YES] This is a DOG!
[BREED] Golden Retriever
```

**2. Classify a non-dog:**
```bash
python classify_dog.py pet_images/cat_01.jpg
```

**Output:**
```
[NO] This is NOT a dog
```

**3. Use different model:**
```bash
python classify_dog.py pet_images/Beagle_01125.jpg alexnet
```

---

## 📋 What It Does

### Step-by-Step Process:

1. **Loads dog breed database** (224 breeds from `dognames.txt`)
2. **Classifies the image** using CNN model (VGG/AlexNet/ResNet)
3. **Checks if it's a dog** by matching classification with dog breed names
4. **If dog detected**, extracts and displays the breed name
5. **If not a dog**, shows what it was classified as

---

## 🎬 Demo Flow

```
Input: Image → Classify → Is it a dog? 
                              ↓
                         YES → Show Breed
                         NO  → Show Classification
```

---

## 📊 Test Results

✅ **Golden Retriever** → Correctly identified as dog, breed: Golden Retriever  
✅ **German Shepherd** → Correctly identified as dog, breed: German Shepherd  
✅ **Cat** → Correctly identified as NOT a dog  

---

## 🚀 Quick Demo Commands

```bash
# Test with a dog
python classify_dog.py pet_images/Golden_retriever_05182.jpg

# Test with a cat
python classify_dog.py pet_images/cat_01.jpg

# Test with different model
python classify_dog.py pet_images/Beagle_01125.jpg resnet
```

---

## 💡 Key Features

- ✅ **Two-step process**: Dog detection → Breed identification
- ✅ **Clear output**: Easy to read results
- ✅ **Multiple models**: VGG, AlexNet, ResNet
- ✅ **Works with any image**: JPG, PNG, etc.
- ✅ **Fast**: Processes single image in seconds

---

## 📁 Files Created

1. **`classify_dog.py`** - Main script for single image classification
2. **`CLASSIFY_DOG_USAGE.md`** - Detailed usage guide
3. **`README_CLASSIFY_DOG.md`** - This file

---

## 🎓 For Your Presentation

**Say:**
*"I've created a streamlined classifier that works in two steps:*
1. *First, it determines if the image contains a dog*
2. *If yes, it identifies the specific breed*

*This makes it perfect for real-world applications where you need to know both whether something is a dog and what breed it is."*

---

**Ready to use!** 🚀

