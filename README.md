# qrcode_detetcor_pkg: ROS 2 QR Code Decoder

This ROS 2 package implements a real-time QR code scanner using OpenCV. It captures video from the default camera, processes frames in grayscale for enhanced detection (optimized for underwater/low-contrast environments), and publishes the decoded data to the ROS 2 logger.

## Features
- **Real-time Detection:** Uses `cv2.QRCodeDetector` for fast and lightweight scanning.
- **Visual Feedback:** Opens a live GUI window showing the camera feed with bounding boxes and decoded text overlaid on the detected QR codes.
- **Grayscale Processing:** Converts frames to grayscale before detection to improve accuracy in varying lighting conditions.
- **ROS 2 Logging:** Automatically logs decoded payloads to the terminal.

## Prerequisites

Ensure you have ROS 2 installed (Humble/Iron/Jazzy). This node requires the following Python libraries:

```bash
pip install opencv-python numpy
