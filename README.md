
# 🎨 Real-time Watercolorizer/Cartoonizer with OpenCV  

This project uses **OpenCV** to apply a watercolor painting effect to your webcam feed in real-time.  
You can also save the watercolorized images directly from the live feed.  

## 📌 Features  
- Real-time watercolor effect using webcam.  
- Press **`s`** to save a watercolorized frame.  
- Press **`q`** to quit the app.  
- Automatically stores captured images in a `captures/` folder.  


## 🛠️ Tech Stack  
- Python 3  
- OpenCV  
- NumPy  
- datetime, os (built-in Python libraries)  


🎮 Controls

s → Save current watercolor frame (captures/watercolor_YYYYMMDD_HHMMSS.png).

q → Quit the app.


💡 Learnings

Applied bilateral filtering for smooth color regions.

Used adaptive thresholding for edge detection.

Combined color + edges to create a watercolor effect.

Built a real-time computer vision app with OpenCV.
