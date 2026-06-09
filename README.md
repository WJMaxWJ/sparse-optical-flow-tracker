# Sparse Optical Flow Tracker

## Project Overview

A real-time sparse optical flow tracking system based on OpenCV.

The project combines:

* Shi-Tomasi Corner Detection
* Lucas-Kanade Sparse Optical Flow
* Forward-Backward Consistency Check
* Multi-Target Feature Tracking
* Trajectory Visualization
* Automatic Feature Re-detection

The system can continuously track feature points in video streams and visualize their motion trajectories in real time.

---

## Features

### Feature Point Detection

Shi-Tomasi corner detector:

```python
cv2.goodFeaturesToTrack()
```

Advantages:

* Fast
* Stable
* Suitable for optical flow tracking
* Robust under illumination changes

---

### Sparse Optical Flow Tracking

Lucas-Kanade Pyramid Optical Flow:

```python
cv2.calcOpticalFlowPyrLK()
```

Supports:

* Multi-scale tracking
* Large motion estimation
* Real-time performance

---

### Forward-Backward Check

Forward Tracking:

Frame(t) → Frame(t+1)

Backward Tracking:

Frame(t+1) → Frame(t)

Consistency error:

FB Error = || P - P' ||

Only reliable points are preserved.

---

### Trajectory Visualization

Each tracked point owns:

* Track ID
* Historical trajectory
* Motion path

Displayed in real time:

* Red circles → current feature points
* Green lines → motion trajectories
* Blue text → Track IDs

---

### Automatic Re-detection

When active feature points become insufficient:

```python
len(active_tracks) < MIN_TRACKS
```

New Shi-Tomasi points are automatically detected.

Existing tracked areas are masked to avoid duplicate detections.

---

## Algorithm Pipeline

Video Input
↓
Grayscale Conversion
↓
Shi-Tomasi Detection
↓
Lucas-Kanade Tracking
↓
Quality Filtering
↓
Forward-Backward Check
↓
Track Update
↓
Trajectory Rendering
↓
Corner Re-detection
↓
Display Results

---

## Requirements

Python 3.9+

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## requirements.txt

```text
opencv-python>=4.8.0
numpy>=1.24.0
```

---

## Run

Camera:

```bash
python main.py
```

Quit:

```text
Q
```

Clear trajectories:

```text
C
```

---

## Project Structure

### track.py

Track object definition.

Stores:

* Track ID
* Historical positions

### tracker.py

Optical flow tracker implementation.

Functions:

* Corner detection
* Optical flow tracking
* Trajectory update
* Re-detection

### config.py

Parameter management.

Contains:

* LK parameters
* Corner parameters
* Thresholds

### main.py

Program entry.

Responsible for:

* Camera acquisition
* Visualization
* User interaction

---

## Experimental Results

The system can:

* Track hundreds of feature points simultaneously
* Maintain trajectories under moderate motion
* Automatically recover from feature loss
* Run in real time on ordinary laptops

Typical FPS:

| Resolution | FPS   |
| ---------- | ----- |
| 640×480    | 40~60 |
| 1280×720   | 25~40 |
| 1920×1080  | 15~25 |

---

## Future Improvements

* Kalman Filter
* ORB Features
* SIFT Features
* SURF Features
* DeepSORT Integration
* Multi-object Tracking
* SLAM Front-End
* Motion Analysis
* Velocity Estimation
* Trajectory Prediction

---

## Applications

* Visual SLAM
* Motion Analysis
* Robotics
* UAV Navigation
* Object Tracking
* Intelligent Surveillance
* Autonomous Driving

---

## Author

OpenCV Sparse Optical Flow Tracking Project

Built with:

* Python
* OpenCV
* NumPy

---

## License

MIT License
