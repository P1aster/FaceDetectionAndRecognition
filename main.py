from deepface import DeepFace

img1_path = 'image1.jpg'
img2_path = 'image2.jpg'

result = DeepFace.verify(
  img1_path,
  img2_path,
)
print(result)