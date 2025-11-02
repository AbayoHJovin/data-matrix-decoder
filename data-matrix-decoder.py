"""
Universal Data Matrix Reader - Windows 11 Compatible
"""

from pylibdmtx.pylibdmtx import decode as dm_decode
from PIL import Image
import cv2
import os
import sys

def read_datamatrix(img_path):
    """Reads and decodes Data Matrix barcodes from a given image path"""
    
    # Check if the image file exists
    if not os.path.exists(img_path):
        print(f"⚠️  File not found: '{img_path}'")
        return None
    
    print("=" * 70)
    print("UNIVERSAL DATA MATRIX READER")
    print("=" * 70)
    print(f"Scanning image: {img_path}\n")
    
    try:
        # Attempt decoding using pylibdmtx
        image_pil = Image.open(img_path)
        detected_codes = dm_decode(image_pil)
        
        if not detected_codes:
            print("❌ No Data Matrix symbol detected.")
            print("\nSuggestions:")
            print("  - Improve lighting or image sharpness")
            print("  - Ensure the Data Matrix is clear and unobstructed")
            print("  - Try adjusting brightness/contrast if needed")
            return None
        
        # Prepare OpenCV image for visualization
        image_cv = cv2.imread(img_path)
        
        print(f"✅ Detected {len(detected_codes)} Data Matrix symbol(s)\n")
        
        extracted_values = []
        
        for idx, symbol in enumerate(detected_codes, 1):
            # Extract textual data
            try:
                decoded_text = symbol.data.decode('utf-8')
            except:
                decoded_text = str(symbol.data)
            
            extracted_values.append(decoded_text)
            
            # Get bounding box info
            box = symbol.rect
            x, y = box.left, box.top
            w, h = box.width, box.height
            
            # Display info in console
            print(f"📦 Data Matrix #{idx}")
            print(f"   Decoded Data: {decoded_text}")
            print(f"   Coordinates: (x={x}, y={y})")
            print(f"   Dimensions: {w}x{h} pixels")
            print(f"   Data Size: {len(decoded_text)} characters")
            print("-" * 70)
            
            # Draw box on image
            cv2.rectangle(
                image_cv,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                3
            )
            
            cv2.putText(
                image_cv,
                f"DM-{idx}",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )
        
        # Save annotated image
        annotated_output = "decoded-datamatrix.png"
        cv2.imwrite(annotated_output, image_cv)
        print(f"\n💾 Output image created: {annotated_output}")
        
        # Show detection result
        cv2.imshow("Data Matrix Results", image_cv)
        print("\n👁️  Press any key to close the preview window...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        return extracted_values
        
    except Exception as err:
        print(f"❌ Exception occurred: {err}")
        return None

if __name__ == "__main__":
    # Path to your test image
    image_input = "data-matrix.png"
    
    # Start decoding process
    output_data = read_datamatrix(image_input)
    
    if output_data:
        print("\n" + "=" * 70)
        print("RESULT SUMMARY - DECODED DATA MATRIX CONTENTS")
        print("=" * 70)
        for i, content in enumerate(output_data, 1):
            print(f"{i}. {content}")
