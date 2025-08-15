import requests 
from PIL import Image
from io import BytesIO
from config import HF_API_KEY

API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"

def generate_image(prompt: str) -> Image.Image:
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = { "inputs": prompt}

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()

        if 'image' in response.headers.get('Content-Type', ''):
            image = Image.open(BytesIO(response.content))
            return image
        else:
            raise Exception("Response does not contain an image.")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error generating image: {e}")

def main():
    print("WELCOME TO THIS TEXT TO IMAGE GENERATOR")
    print("TYPE EXIT TO QUIT.\n")

    while True:
        user_input = input("Enter your prompt: ")
        if user_input.lower() == "exit":
            print("Exiting the program. Goodbye!")
            break
        
        print("\nGENERATING IMAGE...\n")
        try:
            image = generate_image(user_input)
            image.show()

            save = input("Do you want to save the image? (yes/no): ").strip().lower()
            if save == "yes":
                file_name = input("Enter the file name to save the image (without extension): ").strip() or "generated_image"
                file_name = "".join(c for c in file_name if c.isalnum() or c in (' ', '_', '-')).rstrip()
                image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png\n")
        except Exception as e:
            print(f"Error saving image: {e}\n")

        print("-" * 80 + "\n")


if __name__ == "__main__":
    main()