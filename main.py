from deepface import DeepFace


result = DeepFace.verify(
  img1_path = "images/image_1.jpg",
  img2_path = "images/image_2.jpg",
)

print(result["verified"])