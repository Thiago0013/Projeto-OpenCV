import cv2
import numpy as np
import matplotlib.pyplot as plt

caminho_imagem = 'images/image.jpeg'
img = cv2.imread(caminho_imagem, cv2.IMREAD_GRAYSCALE)

if img is None:
    print(f"Erro ao carregar a imagem '{caminho_imagem}'")
    exit()


kernel_gaussian = np.array([[1, 2, 1],
                            [2, 4, 2],
                            [1, 2, 1]]) / 16
img_gaussian_manual = cv2.filter2D(img, -1, kernel_gaussian)

roberts_x = np.array([[1, 0], [0, -1]])
roberts_y = np.array([[0, 1], [-1, 0]])
img_roberts_x = cv2.filter2D(img, cv2.CV_64F, roberts_x)
img_roberts_y = cv2.filter2D(img, cv2.CV_64F, roberts_y)
img_roberts = cv2.magnitude(img_roberts_x, img_roberts_y)
img_roberts = np.uint8(img_roberts)

prewitt_x_kernel = np.array([[-1, 0, 1],
                             [-1, 0, 1],
                             [-1, 0, 1]])
prewitt_y_kernel = np.array([[-1, -1, -1],
                             [0,  0,  0],
                             [1,  1,  1]])
img_prewitt_x = cv2.filter2D(img, cv2.CV_64F, prewitt_x_kernel)
img_prewitt_y = cv2.filter2D(img, cv2.CV_64F, prewitt_y_kernel)
img_prewitt = cv2.magnitude(img_prewitt_x, img_prewitt_y)
img_prewitt = np.uint8(img_prewitt)

sobel_x = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
sobel_y = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
abs_sobel_x = cv2.convertScaleAbs(sobel_x)
abs_sobel_y = cv2.convertScaleAbs(sobel_y)
img_sobel = cv2.addWeighted(abs_sobel_x, 0.5, abs_sobel_y, 0.5, 0)

laplacian = cv2.Laplacian(img, cv2.CV_64F)
img_laplacian = cv2.convertScaleAbs(laplacian)

img_canny = cv2.Canny(img, 100, 200)



titulos = ['Original', 'Gaussiano (Manual)', 'Roberts (Manual)', 'Prewitt (Manual)',
           'Sobel (OpenCV)', 'Laplaciano (OpenCV)', 'Canny (OpenCV)']
imagens = [img, img_gaussian_manual, img_roberts, img_prewitt,
           img_sobel, img_laplacian, img_canny]

plt.figure(figsize=(12, 10))
for i in range(len(imagens)):
    plt.subplot(3, 3, i+1)
    plt.imshow(imagens[i], cmap='gray')
    plt.title(titulos[i])
    plt.xticks([]), plt.yticks([])

plt.tight_layout()
plt.show()