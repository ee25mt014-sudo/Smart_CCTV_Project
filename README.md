# Video to Frame Extraction Using Python and OpenCV

## About the Project

This project is a simple Python application that extracts frames from a video and saves them as image files. I developed this project to understand how videos are processed in Computer Vision and how image datasets can be created from videos.

The program reads a video file frame by frame using OpenCV and saves every 10th frame as a JPEG image. The extracted images can be used for machine learning, face recognition, object detection, and other computer vision applications.

---

## Project Objective

The main objective of this project is to automate the process of converting videos into image datasets. Instead of manually capturing screenshots from a video, this program extracts frames automatically and stores them in a folder.

---

## Technologies Used

- Python
- OpenCV
- OS Module

---

## Project Structure

```text
Video-To-Frame-Extraction/
│
├── VideoToFrame.py
├── README.md
└── Output Frames
    ├── frame_0000.jpg
    ├── frame_0001.jpg
    ├── frame_0002.jpg
    └── ...
```

---

## How the Project Works

1. The program loads a video file.
2. An output folder is created automatically if it does not exist.
3. The video is read frame by frame.
4. Every 10th frame is selected.
5. The selected frame is saved as an image.
6. The process continues until the video ends.

---

## Installation

Install OpenCV using pip:

```bash
pip install opencv-python
```

---

## How to Run

1. Open the project in VS Code or any Python IDE.
2. Update the video path in the script.
3. Update the output folder path.
4. Run the program:

```bash
python VideoToFrame.py
```

After execution, the extracted frames will be available in the output folder.

---

## Input

The input for this project is a video file.

Example:

```text
video.mp4
```

Supported formats include:

- MP4
- AVI
- MOV
- MKV

---

## Output

The output is a collection of image frames extracted from the video.

Example:

```text
frame_0000.jpg
frame_0001.jpg
frame_0002.jpg
frame_0003.jpg
```

The program also displays the total number of frames saved.

---

## Applications

This project can be used for:

- Creating image datasets
- Face recognition projects
- Object detection projects
- Smart CCTV systems
- Video analysis
- Machine learning and deep learning applications

---

## What I Learned

Through this project, I learned:

- How OpenCV handles video processing
- How to read videos frame by frame
- How to save images using Python
- File and folder management using the OS module
- Basics of dataset creation for computer vision projects

---

## Future Improvements

Some improvements that can be added in the future:

- Extract frames based on time intervals
- Add a graphical user interface (GUI)
- Process multiple videos at once
- Resize images automatically
- Integrate face detection before saving frames

---

## Conclusion

This project helped me understand the fundamentals of video processing using OpenCV. It provides a simple and efficient way to convert videos into image datasets, which can be used in various computer vision and machine learning applications.

## Author

**Bharath Naragund**
