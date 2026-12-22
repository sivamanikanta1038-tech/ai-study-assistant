import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])


def study_assistant_ui(user_prompt):

    if not user_prompt.strip():
        return "Please enter a question first!"

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a friendly AI study assistant. Explain concepts in simple language with clear headings and examples."
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    return response.choices[0].message.content


with gr.Blocks(theme=gr.themes.Soft()) as app:

    gr.Markdown("# 🎓 AI Study Assistant")

    gr.Markdown(
        "Learn difficult concepts easily with your personal AI tutor."
    )

    question = gr.Textbox(
        label="What do you want to learn today?",
        placeholder="Example: Explain Generative AI with a simple example...",
        lines=3
    )

    explain_btn = gr.Button(
        "✨ Explain My Question",
        variant="primary"
    )

    answer = gr.Markdown()

    explain_btn.click(
        fn=study_assistant_ui,
        inputs=question,
        outputs=answer
    )

    gr.Examples(
        examples=[
            "Explain Generative AI in simple words",
            "Explain Python functions with examples",
            "What is an API and how does it work?",
            "Explain Machine Learning like I am a beginner"
        ],
        inputs=question
    )

app.launch()

import spaces

@spaces.GPU(duration=1)
def _zero_gpu_compatibility():
    return None
