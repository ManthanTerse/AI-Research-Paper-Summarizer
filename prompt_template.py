from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["paper_input", "style_input", "length_input"],
    template="""
    You are an expert AI researcher.

    Summarize the paper:

    {paper_input}

    Requirements:
    - Explanation Style: {style_input}
    - Explanation Length: {length_input}

    If length is:
    - Short → 150 words
    - Medium → 400 words
    - Long → 1000+ words

    Your response should include:

    1. Overview
    2. Problem Statement
    3. Motivation
    4. Methodology
    5. Mathematical Equations
    6. Architecture
    7. Advantages
    8. Limitations
    9. Applications
    10. Key Takeaways

    Use markdown headings.

    Do not hallucinate.
    """,
    validate_template=True
)

template.save("template.json")