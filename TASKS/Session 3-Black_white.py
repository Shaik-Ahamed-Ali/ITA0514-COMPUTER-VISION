import cv2
import numpy as np

img = np.zeros((500, 500, 3), dtype=np.uint8)

img[:, 250:500] = (255, 255, 255)

cv2.imshow("Black and White Background", img)

cv2.waitKey(0)
cv2.destroyAllWindows()