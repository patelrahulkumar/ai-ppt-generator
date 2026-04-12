
# ai-ppt-generator 

### LLM-Based Smart Presentation Generator with Visual Intelligence

---

##  Overview

ai-ppt-generator AI converts raw Markdown input into structured, visually-rich PowerPoint presentations using Large Language Models (LLMs) and automated design pipelines.

---

##  Features

*  Markdown → PPTX conversion
*  Auto background generation
*  Context-aware image generation (real-time)
*  Chart detection & rendering
*  Clean slide layout (Title, Subtitle, Content)
*  Intelligent slide structuring using LLM

---

## System Architecture

```text
Input (MD)
   ↓
LLM Processing (Gemini)
   ↓
Slide Structuring (JSON)
   ↓
Visual Engine (Images, Charts)
   ↓
PPT Builder (python-pptx)
   ↓
Output PPTX
```

---

##  How to Run

```bash
pip install -r requirements.txt
python main.py
```

Enter file path when prompted.

---

## Output

Generated PPTs are saved in `/output` folder.

---

## Example

Input: README.md
Output: Auto-generated PPT with structured slides and visuals

---

## Key Design Decisions

* Used LLM for semantic slide structuring
* Grid-based layout to avoid overlap
* Dynamic file generation to prevent overwrite
* Real-time image fetching for relevance

---

## Innovation

* Fully automated content → design pipeline
* Context-aware visual generation
* No manual slide creation required

---
=======
