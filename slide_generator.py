from langchain_core.prompts import ChatPromptTemplate
import json
import re

def generate_slides(llm, text):

    prompt = ChatPromptTemplate.from_template("""
You are an expert PPT generator.

STRICT RULES:
- One idea per slide
- Max 5 points
- Each slide must have a relevant visual keyword

IMPORTANT:
Generate a SHORT and CLEAR keyword for image search.

Return ONLY JSON:
[
  {{
    "title": "",
    "subtitle": "",
    "points": [],
    "type": "chart/process/concept",
    "keyword": ""
  }}
]

Content:
{text}
""")

    chain = prompt | llm
    response = chain.invoke({"text": text})

    raw_output = response.content.strip()

    print("\n RAW LLM OUTPUT:\n", raw_output)

    #  Safe JSON parsing
    try:
        return json.loads(raw_output)
    except:
        match = re.search(r'\[.*\]', raw_output, re.DOTALL)
        if match:
            return json.loads(match.group())
        else:
            raise ValueError(" Invalid JSON from LLM")