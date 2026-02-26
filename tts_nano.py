import os
import time

# --- THE FIX FOR vLLM ---
# 1. Disable the experimental V1 multiprocess engine (Fixes the Python 3.13 crash)
os.environ["VLLM_USE_V1"] = "0"

# 2. Limit vLLM to 60% of your RTX 4070's VRAM (Leaves plenty of room for Ubuntu)
os.environ["VLLM_GPU_MEMORY_UTILIZATION"] = "0.6"

# Now we can safely import the library
from plapre import Plapre

def main():
    print("Loading Plapre Nano model into VRAM...")
    
    # Initialize the Nano model
    tts = Plapre("syvai/plapre-nano")
    
    #print("\nModel loaded successfully! Available built-in speakers:")
    #print(tts.list_speakers())
    
    # Text to synthesize
    text = "Hej, dette er en test af Plapre Nano, der kører lokalt på mit RTX 4070 grafikkort i Ubuntu."
    output_filename = "nano_output.wav"
    
    print(f"\nGenerating speech for: '{text}'")
    start_time = time.time()
    
    # Generate the audio
    tts.speak(
        text, 
        output=output_filename,
        speaker="ida",           
        split_sentences=True,    
        temperature=0.8          
    )
    
    generation_time = time.time() - start_time
    print(f"Success! Audio generated in {generation_time:.2f} seconds.")
    print(f"File saved to: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    main()