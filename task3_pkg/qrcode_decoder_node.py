# !usr/bin/env python3
import rclpy
from rclpy.node import Node
import cv2
import numpy as np

class decoder(Node):
    def __init__(self):
        super().__init__('decoder')
        self.get_logger().info('QR Code Decoder Node has been started.')
        
        # Initialize QR Code detector
        self.qr_detector = cv2.QRCodeDetector()

        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            self.get_logger().error("Could not open video camera!")
            exit()
            
        self.create_timer(0.1, self.scan_callback)
    # QR code scanning callback
    def scan_callback(self):
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().error('Failed to capture image')
            return
        
        # Convert to grayscale for better detection in underwater conditions
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect and decode QR code using grayscale image
        data, points, straight_qrcode = self.qr_detector.detectAndDecode(gray)

        if points is not None and len(data) > 0:
            # Log the decoded QR code data
            self.get_logger().info(f"QR Code Data: {data}")
            
            # Draw bounding box around QR code
            points = points[0].astype(int)
            for i in range(len(points)):
                pt1 = tuple(points[i])
                pt2 = tuple(points[(i + 1) % len(points)])
                cv2.line(frame, pt1, pt2, (0, 255, 0), 3)
            
            # Put the decoded text on the frame
            cv2.putText(frame, data, (points[0][0], points[0][1] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        #To open a window and show the frame
        cv2.imshow('QR Code Scanner', frame)
        cv2.waitKey(1)

    # Cleanup resources on destruction
    def __del__(self):
        try:
            if hasattr(self, 'cap') and self.cap is not None and self.cap.isOpened():
                self.cap.release()
        except Exception:
            pass
        try:
            cv2.destroyAllWindows()
        except Exception:
            pass
# Main function to run the node
def main(args=None):
    rclpy.init(args=args)
    node = decoder()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()