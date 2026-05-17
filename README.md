
# 🔷 QR Spoofing & Detection System

A web application that detects malicious or spoofed QR codes using machine learning and security checks.

---

## 🚀 Features

- Scan QR from image
- Detect malicious URLs
- AI-based confidence score
- History tracking
- Export history (Excel)
- Sound alert system
- User authentication with JWT

---

## 🛠️ Tech Stack

- Python, Flask
- MongoDB
- Scikit-learn
- OpenCV, Pyzbar
- HTML, CSS, JavaScript

---

## ⚙️ Installation

pip install -r requirements.txt  
python app.py  

Open: http://localhost:5000

---
---

## 🔐 Authentication

- JWT-based login system
- Token stored in localStorage
- Protected API routes

---

## 🤖 How it works

1. User uploads QR image
2. System decodes QR using Pyzbar
3. Extracted URL is:
   - Checked using rule-based security
   - Passed to ML model
4. Confidence score is generated
5. Result shown as:
   - Safe ✅
   - Suspicious ⚠️
   - Unsafe ❌

---

## 📊 Output Example

- Status: Unsafe ❌
- Confidence: 85%
- Reason: Suspicious domain detected

---

## 📌 Future Improvements

- 📷 Live camera QR scanning
- 🌐 Deploy online
- 📊 Analytics dashboard
- 🔐 Advanced threat detection

---

---

## 📜 License

This project is for educational purposes.
=======
# QR-Spoofing-and-Detection

