import cv2
import matplotlib.pyplot as plt

image = cv2.imread("image.jpg")

image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)


#get image dimensions 
height, width,_ = image.shape

#rect 1st rectangle on the top coner 
rect1_width, rect1_height = 150, 150
top_left1 = (20,20)#padding 
bottom_right1 = (top_left1[0] + rect1_width, top_left1[1] + rect1_height)
cv2.rectangle(image_rgb, top_left1, bottom_right1, (0,255,253), 3)


#draw 2nd rectangle on th ebottom right coner
rect2_width, rect2_height = 200, 150 
top_left2 = (width-rect2_width -20 , height - rect2_height - 20)
bottom_right2 = (top_left2[0] + rect2_width , top_left2[1] + rect2_height )
cv2.rectangle(image_rgb,top_left2, bottom_right2,(0,0,255),3)

central1_x = top_left1 [0] + rect1_width // 2
central1_y = top_left1 [1] + rect1_height // 2  
central2_x = top_left2 [0] + rect2_width // 2
central2_y = top_left2 [1] + rect2_height // 2

cv2.circle(image_rgb, (central1_x, central1_y), 15, (0,255,0), -1)
cv2.circle(image_rgb, (central2_x, central2_y), 5, (0,255,0), -1)


cv2.line(image_rgb, (central1_x, central1_y), (central2_x, central2_y), (255,0,0), 3 )


font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(image_rgb, "Region 1", (top_left1[0], top_left1[1] - 8), font, 0.7, (255,255,255), 1, cv2.LINE_AA)
plt.imshow(image_rgb)
plt.show()