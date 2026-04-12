import json
from parser import read_file
from llm import get_llm
from slide_generator import generate_slides
from ppt_builder import create_ppt
import shutil
import os

if os.path.exists("temp"):
    shutil.rmtree("temp")

def main():
    file_path = input("Enter file path: ")

    text = read_file(file_path)

    llm = get_llm()

    slides_data = generate_slides(llm, text)

    ppt_path = create_ppt(slides_data)

    # print("\n PPT Generated Successfully!")
    print(f" Saved at: {ppt_path}")

    print("\n PPT Generated Successfully!")
    print(" Path:", ppt_path)
    print(" Location: output/presentation.pptx")

if __name__ == "__main__":
    main()