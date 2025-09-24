import cv2
import numpy
def apply_filter(image, filter_type):
    """Applies a filter to the given image"""
    filtered_image=image.copy()
    if filter_type == "red_tint":
        filtered_image[:,:,1]=0
        filtered_image[:,:,0]=0
    elif filter_type == "green_tint":
        filtered_image[:,:,0]=0
        filtered_image[:,:,2]=0
    elif filter_type == "blue_tint":
        filtered_image[:,:,1]=0
        filtered_image[:,:,2]=0
    elif filter_type == "sobel":
        gray_image=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        sobel_x=cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y=cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
        combined_sobel=cv2.bitwise_or(sobel_x.astype('uint8'),sobel_y.astype('uint8'))
        filtered_image=cv2.cvtColor(combined_sobel, cv2.COLOR_GRAY2BGR)
    elif filter_type =="canny":
        gray_image=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges=cv2.Canny(gray_image, 100, 200)
        filtered_image=cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    return filtered_image
image_path='bird.jpg'
image=cv2.imread(image_path)
if image is None:
    print(f"Error: image not found")
else:
    filter_type="original"
    print("Press the following keys to apply filters:")
    print("r: red_tint")
    print("g: green_tint")
    print("b: blue_tint")
    print("s: sobel")
    print("c: canny")
    print("q: quit")
    while True:
        filtered_image=apply_filter(image, filter_type)
        cv2.imshow("Filtered Image", filtered_image)
        key=cv2.waitKey(0) & 0xFF
        if key==ord('r'):
            filter_type="red_tint"
        if key==ord('g'):
            filter_type="green_tint"
        if key==ord('b'):
            filter_type="blue_tint"
        if key==ord('s'):
            filter_type="sobel"
        if key==ord('c'):
            filter_type="canny"
        if key==ord('q'):
            print("Exiting...")
            break
        else:
            print("Invalid key value please use r,g, b, s, c or q")
cv2.destroyAllWindows(  )