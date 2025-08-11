# Plate Detection
Fine-tuned Yolo model to perform weightlifting plate detection on a barbell.

# 📖 Overview
This repository implements a custom Yolo11 model for detecting weightlifting plates on a barbell. This is an end-to-end project that involves data collection, model training, and inference on videos via an interactive Jupyter notebook. The dataset consists of videos of weightlifting plates from various angles and lighting conditions of the barbell back squat and deadlift exercises. The dataset has been annotates with bounding boxes around the plate stacks in Roboflow.

# 🚀 Features
- **Data Collection**: Scripts to collect images of weightlifting plates.
- **Model Training**: Fine-tuning a Yolo11 model on the collected dataset.
- **High Performance**: Achieved over 90% mAP50-95 on the validation set.

# 📦 Requirements
To run this project, you need to install the required Python packages. You can do this by running:
```bash
pip install -r requirements.txt
```

# 📥 Data Collection
To collect images of weightlifting plates, you can use the provided scripts in the `src/` directory. Be sure to have recorded videos of the exercises and run the scripts to extract frames and annotate them. 

If you want to use your own dataset, you can add your own bounding box annotations in the Roboflow format to the `data/` directory. Be sure to name the folder **`plate_detection`**. Note that the training script expects a specific file from the test dataset, so ensure you have edited the script to show a test sample from your dataset.

# 🏋️‍♂️ Training
To train the model, run the following command:
```bash
cd src
python training.py
```
This will start the training process using the Yolo11 architecture. The model will be saved in the `runs/` directory. You can monitor the training progress in the terminal.

# 🧪 Usage Examples
Uploading a video and running inference:
```bash 
cd notebooks
jupyter notebook yolo_video_inference.ipynb
```

# 📂 Project Structure
```bash
plate-detection/
├── .venv/                 # Virtual environment directory
├── data/                  # Dataset directory
├── notebooks/             # Jupyter notebooks for inference
├── runs/                  # Yolo training runs and results
├── src/                   # Source code for training and inference
├── .gitignore             # Git ignore file
├── .gitattributes         # Git attributes file
├── LICENSE                # Project license
├── README.md              # Project documentation
└── requirements.txt       # Python dependencies
```

# 🔭 Future Work
- **Model Optimization**: Explore model pruning and quantization for faster inference.
- **Deployment**: Create a web application for real-time plate detection.
- **Extended Dataset**: Collect more diverse data for better generalization, e.g. different exercises and expanding weight plate types.
- **Integration**: Integrate with further applications like fitness tracking or exercise analysis.

# 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details

# 📫 Contact
Interested in collaborating or have questions? Reach out via GitHub issues or email.

- **Author**: Arif A. Othman
- **Email**: arithman34@hotmail.com
- **GitHub**: [arithman34](https://github.com/arithman34)
- **LinkedIn**: [arithman34](https://www.linkedin.com/in/arithman34/)