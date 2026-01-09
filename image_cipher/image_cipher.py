from PIL import Image
import os
import requests

def download_sample_image(save_path="C:/Users/student/Desktop/image_cipher/test.jpg"):
    # Fixed URL: direct JPG from Pexels (always valid)
    url = "https://images.pexels.com/photos/1906658/pexels-photo-1906658.jpeg"
    try:
        response = requests.get(url, stream=True)
        if response.status_code == 200:
            with open(save_path, "wb") as f:
                f.write(response.content)
            print(f"✅ Sample image downloaded successfully → {save_path}")
        else:
            print(f"❌ Failed to download image. Status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Error downloading image: {e}")

def encrypt_image(input_image_path, output_image_path, key):
    try:
        image = Image.open(input_image_path)
        pixels = image.load()
        width, height = image.size
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                r = (r + key) % 256
                g = (g + key) % 256
                b = (b + key) % 256
                pixels[x, y] = (r, g, b)
        image.save(output_image_path)
        print(f"✅ Image encrypted successfully → {output_image_path}")
    except Exception as e:
        print(f"❌ Error during encryption: {e}")

def decrypt_image(input_image_path, output_image_path, key):
    try:
        image = Image.open(input_image_path)
        pixels = image.load()
        width, height = image.size
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                r = (r - key) % 256
                g = (g - key) % 256
                b = (b - key) % 256
                pixels[x, y] = (r, g, b)
        image.save(output_image_path)
        print(f"✅ Image decrypted successfully → {output_image_path}")
    except Exception as e:
        print(f"❌ Error during decryption: {e}")

def validate_image_path(path):
    if not os.path.exists(path):
        print("❌ File does not exist. Downloading a sample image...")
        download_sample_image(path)
    if os.path.getsize(path) == 0:
        print("❌ File is empty (0 bytes). Downloading a sample image...")
        download_sample_image(path)
    try:
        Image.open(path)
    except Exception:
        print("❌ File is not a valid image format. Downloading a sample image...")
        download_sample_image(path)
    return True

def main():
    print("=== Advanced Image Encryption Tool ===")
    while True:
        print("\nOptions:")
        print("1. Encrypt Image")
        print("2. Decrypt Image")
        print("3. Exit")

        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == "3":
            print("👋 Goodbye!")
            break

        input_image = input("Enter input image path: ").strip()
        output_image = input("Enter output image path: ").strip()

        validate_image_path(input_image)

        try:
            key = int(input("Enter secret key (number): "))
        except ValueError:
            print("❌ Invalid key. Please enter a number.")
            continue

        if choice == "1":
            encrypt_image(input_image, output_image, key)
        elif choice == "2":
            decrypt_image(input_image, output_image, key)
        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()