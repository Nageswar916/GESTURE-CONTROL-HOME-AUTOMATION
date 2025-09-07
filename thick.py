from simple_image_download import simple_image_download as simp

def speak(message):
    # Placeholder for the speak function
    print(message)  # Replace with actual speech functionality if needed

# Main loop to get user input
while True:
    my_text = input("What would you like to do? ")  # Get user input

    if "download image of" in my_text:
        query = my_text.replace("download image of", "").strip()
        response = simp.simple_image_download()
        
        try:
            # Attempt to download the image
            response.download(query, 1)  # Downloads 1 image
            speak(f"Downloaded an image of {query}.")
        except Exception as e:
            # Handle any exceptions that occur during the download
            print(f"Error downloading image: {e}")
            speak("Sorry, I couldn't download the image. Please try again.")
    elif my_text.lower() == "exit":
        break  # Exit the loop if the user types "exit"