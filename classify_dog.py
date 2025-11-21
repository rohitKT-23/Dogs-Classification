#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dog Image Classifier
Takes a single image, checks if it's a dog, and if so, identifies the breed.
"""

import sys
import os
from classifier import classifier

def load_dog_names(dogfile='dognames.txt'):
    """
    Loads dog names from a text file into a dictionary.
    
    Parameters:
        dogfile (str): Path to the file containing dog names
    
    Returns:
        dict: Dictionary with dog names as keys
    """
    dognames_dic = {}
    
    try:
        with open(dogfile, "r") as infile:
            line = infile.readline()
            while line != "":
                line = line.strip().lower()
                if line and line not in dognames_dic:
                    dognames_dic[line] = 1
                line = infile.readline()
    except FileNotFoundError:
        print(f"Error: Could not find {dogfile}")
        sys.exit(1)
    
    return dognames_dic

def is_dog(label, dognames_dic):
    """
    Checks if a label contains a dog breed name.
    
    Parameters:
        label (str): The classification label
        dognames_dic (dict): Dictionary of dog breed names
    
    Returns:
        bool: True if label contains a dog breed, False otherwise
    """
    label_lower = label.lower()
    
    # Check if any dog breed name is in the label
    for dog_name in dognames_dic:
        if dog_name in label_lower:
            return True
    
    return False

def extract_breed(label, dognames_dic):
    """
    Extracts the dog breed from a classification label.
    
    Parameters:
        label (str): The classification label
        dognames_dic (dict): Dictionary of dog breed names
    
    Returns:
        str: The dog breed name if found, None otherwise
    """
    label_lower = label.lower()
    
    # Find the matching dog breed
    for dog_name in dognames_dic:
        if dog_name in label_lower:
            return dog_name
    
    return None

def classify_dog_image(image_path, model='vgg', dogfile='dognames.txt'):
    """
    Classifies a single image: checks if it's a dog, and if so, identifies the breed.
    
    Parameters:
        image_path (str): Path to the image file
        model (str): CNN model to use ('vgg', 'alexnet', or 'resnet')
        dogfile (str): Path to file containing dog breed names
    
    Returns:
        dict: Dictionary with classification results
    """
    # Check if image file exists
    if not os.path.exists(image_path):
        print(f"Error: Image file '{image_path}' not found!")
        return None
    
    # Load dog names
    print("Loading dog breed database...")
    dognames_dic = load_dog_names(dogfile)
    print(f"[OK] Loaded {len(dognames_dic)} dog breeds\n")
    
    # Classify the image
    print(f"Classifying image: {image_path}")
    print(f"Using model: {model.upper()}")
    print("Processing...\n")
    
    try:
        classification = classifier(image_path, model)
    except Exception as e:
        print(f"Error during classification: {e}")
        return None
    
    # Check if it's a dog
    is_dog_result = is_dog(classification, dognames_dic)
    breed = extract_breed(classification, dognames_dic) if is_dog_result else None
    
    # Prepare results
    results = {
        'image_path': image_path,
        'model': model,
        'classification': classification,
        'is_dog': is_dog_result,
        'breed': breed
    }
    
    return results

def print_results(results):
    """
    Prints the classification results in a user-friendly format.
    
    Parameters:
        results (dict): Dictionary with classification results
    """
    if results is None:
        return
    
    print("=" * 60)
    print("CLASSIFICATION RESULTS")
    print("=" * 60)
    print(f"\nImage: {results['image_path']}")
    print(f"Model: {results['model'].upper()}")
    print(f"\nRaw Classification: {results['classification']}")
    print("\n" + "-" * 60)
    
    if results['is_dog']:
        print("[YES] This is a DOG!")
        if results['breed']:
            print(f"[BREED] {results['breed'].title()}")
        else:
            print("[WARNING] Could not determine specific breed")
    else:
        print("[NO] This is NOT a dog")
        print(f"  Classified as: {results['classification']}")
    
    print("-" * 60)
    print()

def main():
    """
    Main function to run the dog classifier.
    """
    print("\n" + "=" * 60)
    print("DOG IMAGE CLASSIFIER")
    print("=" * 60 + "\n")
    
    # Get image path from command line or user input
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        image_path = input("Enter the path to the image: ").strip().strip('"').strip("'")
    
    # Get model from command line (optional)
    model = 'vgg'  # default
    if len(sys.argv) > 2:
        model = sys.argv[2].lower()
        if model not in ['vgg', 'alexnet', 'resnet']:
            print(f"Warning: Unknown model '{model}'. Using 'vgg' instead.")
            model = 'vgg'
    
    # Classify the image
    results = classify_dog_image(image_path, model)
    
    # Print results
    print_results(results)
    
    return results

if __name__ == "__main__":
    main()

