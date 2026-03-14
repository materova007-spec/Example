import cv2
import pandas 

img1 = cv2.imread("gato1.jpeg", 0)


img2 = cv2.imread("perro.jpeg", 0)

img3 = cv2.imread("Uribe.webp", 0)

orb = cv2.ORB_create()

listaImagenes = [img2,img3]
def clasificarImagenes(imagenReferencia,imagenAClasificar):    
    kp1, des1 = orb.detectAndCompute(imagenReferencia, None)
    kp2, des2 = orb.detectAndCompute(imagenAClasificar, None)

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
    if porcentaje < 0.8:
        print("Es un gato")
    else:
        print("No es un gato")
    
for imagen in listaImagenes:
    clasificarImagenes(img1,imagen)