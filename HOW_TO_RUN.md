# Pet Image Classification Project - Step-by-Step Guide

## 📋 Overview
This project uses pretrained CNN models (ResNet, AlexNet, VGG) to classify pet images and compare their performance. It classifies images as dogs or non-dogs, identifies dog breeds, and provides detailed accuracy statistics.

---

## 🚀 Step 1: Prerequisites

### Required Software:
1. **Python 3.7+** (Check version: `python --version`)
2. **pip** (Python package installer)

### Required Python Packages:
- Pillow (PIL)
- PyTorch
- torchvision

---

## 📦 Step 2: Install Dependencies

Open your terminal/command prompt and navigate to the project directory:

```bash
cd C:\Users\RohitKumarTiwari\Downloads\classify-pet-images\classify-pet-images
```

Install required packages:

```bash
pip install Pillow torch torchvision
```

**Note:** This may take a few minutes as PyTorch is a large package (~500MB). The models will be downloaded automatically on first run.

---

## 🎯 Step 3: Understanding the Project Structure

### Key Files:
- `check_images.py` - Main script that runs the classification
- `classifier.py` - Contains the CNN model classifier function
- `pet_images/` - Folder containing images to classify
- `dognames.txt` - List of dog breed names
- `imagenet1000_clsid_to_human.txt` - ImageNet class labels

### Available Models:
- **vgg** - VGG16 (default, good balance)
- **alexnet** - AlexNet (faster)
- **resnet** - ResNet18 (modern architecture)

---

## ▶️ Step 4: Running the Project

### Option A: Run with Default Settings (VGG Model)

**Command:**
```bash
python check_images.py --dir pet_images/ --arch vgg --dogfile dognames.txt
```

**What happens:**
1. Loads the VGG16 pretrained model (downloads if first time)
2. Processes all images in `pet_images/` folder
3. Extracts labels from filenames
4. Classifies each image
5. Compares predictions with ground truth
6. Displays detailed results

---

### Option B: Run with Different Models

**AlexNet:**
```bash
python check_images.py --dir pet_images/ --arch alexnet --dogfile dognames.txt
```

**ResNet:**
```bash
python check_images.py --dir pet_images/ --arch resnet --dogfile dognames.txt
```

---

### Option C: Run All Models at Once (Batch Mode)

**Windows:**
```bash
run_models_batch.bat
```

**What happens:**
- Runs all three models sequentially
- Saves output to separate text files:
  - `resnet_pet-images.txt`
  - `alexnet_pet-images.txt`
  - `vgg_pet-images.txt`

**To view results:**
```bash
type vgg_pet-images.txt
```

---

## 📊 Step 5: Understanding the Output

### Output Sections:

#### 1. **Command Line Arguments**
Shows the parameters used for the run.

#### 2. **Pet Image Label Dictionary**
Lists the first 10 images and their extracted labels from filenames.

#### 3. **Match Results**
Shows which images were correctly classified:
- **MATCH:** Correct classifications
- **NOT A MATCH:** Incorrect classifications

#### 4. **Dog/Not-Dog Classification**
Shows if images were correctly identified as dogs (1) or non-dogs (0).

#### 5. **Statistics Summary**
```
*** Results Summary for CNN Model Architecture VGG ***
N Images            :  40
N Dog Images        :  30
N Not-Dog Images    :  10
 
pct_match           :  87.5      # Overall accuracy
pct_correct_dogs    : 100.0      # Dog detection accuracy
pct_correct_breed   :  93.3      # Breed identification accuracy
pct_correct_notdogs : 100.0      # Non-dog detection accuracy
```

#### 6. **Runtime Information**
Shows total execution time.

---

## 🎓 Step 6: Demonstration Tips

### For Presentations:

1. **Start with a simple test:**
   ```bash
   python test_classifier.py
   ```
   This tests a single image classification.

2. **Show the project structure:**
   - Point out the `pet_images/` folder
   - Explain how labels are extracted from filenames

3. **Run with VGG model:**
   - Explain it's the default model
   - Show the real-time classification process

4. **Compare models:**
   - Run all three models using batch script
   - Compare accuracy metrics
   - Discuss which model performs best

5. **Explain the results:**
   - Show correct classifications
   - Discuss misclassifications
   - Explain the statistics

---

## 🔍 Step 7: Interpreting Results

### Key Metrics:

- **pct_match (Overall Accuracy):**
  - Percentage of images correctly classified
  - Higher is better

- **pct_correct_dogs:**
  - How well the model identifies dogs vs non-dogs
  - Should be close to 100%

- **pct_correct_breed:**
  - Accuracy of breed identification for dog images
  - More challenging metric

- **pct_correct_notdogs:**
  - How well non-dog images are identified
  - Should be close to 100%

### Example Good Results:
- Overall Match: 85-90%
- Dog Detection: 95-100%
- Breed Accuracy: 85-95%
- Non-Dog Detection: 95-100%

---

## ⚠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'PIL'"
**Solution:** Install Pillow
```bash
pip install Pillow
```

### Issue: "ModuleNotFoundError: No module named 'torch'"
**Solution:** Install PyTorch
```bash
pip install torch torchvision
```

### Issue: Models downloading slowly
**Solution:** This is normal on first run. Models are:
- ResNet18: ~45MB
- AlexNet: ~233MB
- VGG16: ~528MB

### Issue: "FileNotFoundError"
**Solution:** Make sure you're in the project directory:
```bash
cd C:\Users\RohitKumarTiwari\Downloads\classify-pet-images\classify-pet-images
```

---

## 📝 Quick Reference Commands

```bash
# Navigate to project
cd C:\Users\RohitKumarTiwari\Downloads\classify-pet-images\classify-pet-images

# Install dependencies
pip install Pillow torch torchvision

# Test single image
python test_classifier.py

# Run with VGG (default)
python check_images.py --dir pet_images/ --arch vgg --dogfile dognames.txt

# Run with AlexNet
python check_images.py --dir pet_images/ --arch alexnet --dogfile dognames.txt

# Run with ResNet
python check_images.py --dir pet_images/ --arch resnet --dogfile dognames.txt

# Run all models (batch)
run_models_batch.bat
```

---

## 🎯 Expected Runtime

- **Single model run:** ~30-60 seconds (depending on hardware)
- **Batch run (all 3 models):** ~2-3 minutes
- **First run:** Additional time for model downloads

---

## 💡 Tips for Best Presentation

1. **Prepare in advance:** Run the project once before demonstrating
2. **Show the process:** Let the audience see the classification happening
3. **Explain the models:** Briefly explain what CNN models are
4. **Compare results:** Show how different models perform differently
5. **Discuss accuracy:** Explain what the metrics mean in practical terms

---

## 📚 Additional Information

- **Project Purpose:** Compare CNN architectures for image classification
- **Dataset:** 40 images (30 dogs, 10 non-dogs)
- **Models Used:** Pretrained ImageNet models
- **Output Format:** Detailed statistics and classification results

---

**Good luck with your presentation! 🚀**

