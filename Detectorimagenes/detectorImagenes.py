import cv2

img1 = cv2.imread("Uribe.webp", 0)


img2 = cv2.imread("petro.webp", 0)

orb = cv2.ORB_create()

kp1, des1 = orb.detectAndCompute(img1, None)
kp2, des2 = orb.detectAndCompute(img2, None)

bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = bf.match(des1, des2)

matches = sorted(matches, key=lambda x: x.distance)

resultado = cv2.drawMatches(img1, kp1, img2, kp2, matches[:20], None)

good_matches = [m for m in matches if m.distance < 50]

porcentaje = (len(good_matches) / len(kp1)) * 100

print("Coincidencia: ",porcentaje)

cv2.imshow("Coincidencias", resultado)
cv2.waitKey(0)
cv2.destroyAllWindows()

def clasificarImagenes(ImagenBase,imagenAclasificar):