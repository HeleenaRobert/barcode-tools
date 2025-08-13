# 📦 Barcode Generator & Reader

![Banner](assets/banner.png)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Latest-green.svg)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Made by Heleena Robert](https://img.shields.io/badge/Made%20by-Heleena%20Robert-8A2BE2?style=flat-square)](https://github.com/HeleenaRobert)

A complete utility toolkit to **generate** and **read** barcodes in Python — from files, folders, or even real-time using your webcam.

---

## ✨ Features

✅ Generate barcodes from text or data  
✅ Batch barcode generation  
✅ Read and decode barcodes from images  
✅ Real-time barcode scanning using webcam  
✅ Easy CLI + Input/Output folder structure

---

## 📁 Folder Structure

```Structure
barcode-tools/
│ 
├── assets/
│   ├── banner.png
│   └── barcode.png
│ 
├── generator/
│   ├── barcode_generator_simple.py
│   ├── barcode_generator_batch.py
│   └── output/
│       └── barcode.png
│ 
├── reader/
│   ├── barcode_reader_image_single.py
│   ├── barcode_reader_image_batch.py
│   ├── barcode_reader_webcam.py
│   └── input/
│       └── barcode.png
│ 
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## ⚙️ Installation

Make sure you have Python 3.8+ installed.

```bash
pip install -r requirements.txt
```

---

## 🚀 How to Use

### 🔧 Barcode Generator

#### ➤ `barcode_generator_simple.py`

Generates one barcode image with hardcoded data.

#### ➤ `barcode_generator_batch.py`

Run it and choose:

- `1` → enter single input manually
- `2` → enter multiple lines (type `END` to finish)

Barcodes are saved in `/generator/output/`.

---

### 🧪 Barcode Reader

#### ➤ `barcode_reader_image_single.py`

Reads the **first image** inside `/reader/input/`

#### ➤ `barcode_reader_image_batch.py`

Reads and decodes **all images** inside `/reader/input/`

#### ➤ `barcode_reader_webcam.py`

Starts webcam and scans barcodes in real time.  
Press `q` to exit the feed.

---

## 🖼️ Example Output

Here’s a sample generated barcode image:

![Sample Barcode](assets/barcode.png)

---

## 📜 License

[MIT License](LICENSE) © 2025 Vergil Heleena  
You’re free to use, modify, and share with ❤️

---

## 👩‍💻 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
