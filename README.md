# YouTube Auto-Skip Bot 📺

An automated bot that detects and clicks the "Skip Ad" button on YouTube videos using computer vision.

## 🚀 How it Works
The bot uses **OpenCV** to scan your screen for the "Skip Ad" button image (`skip.png`). Once detected, it uses **PyAutoGUI** to automatically move the cursor and click the button for you.

While this version runs on PC, it can be used to control Android devices if you are mirroring your phone screen (via tools like **Scrcpy**).

### Features
- **Real-time Detection**: Scans the screen every second for the skip button.
- **Toggle Control**: Press `F8` to turn the bot on or off.
- **Template Matching**: High-accuracy detection using OpenCV's template matching.

## 🛠 Prerequisites
You will need Python installed along with the following libraries:
```bash
pip install opencv-python pyautogui numpy keyboard
```

## 🎮 Usage
1. Open your YouTube video.
2. Run the script: `python youtubeskip.py`.
3. Press **F8** to enable the bot.
4. The bot will now automatically click "Skip Ad" whenever it appears!
5. Press **ESC** to stop the bot.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
