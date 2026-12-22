
import os
import gradio as gr
from groq import Groq


def study_assistant_ui(user_prompt):
    if not user_prompt or not user_prompt.strip():
        return "Please enter a question first."

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "API key is not configured. Please contact the administrator."

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a friendly AI study assistant. "
                        "Explain difficult topics in simple language. "
                        "Use headings, examples and step-by-step explanations."
                    )
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Something went wrong: {str(e)}"


with gr.Blocks(theme=gr.themes.Soft()) as app:

    gr.Markdown("# 🎓 AI Study Assistant")
    gr.Markdown(
        "Your personal AI tutor. Learn difficult concepts easily."
    )

    question = gr.Textbox(
        label="What do you want to learn today?",
        placeholder="Example: Explain Generative AI with examples...",
        lines=4
    )

    explain_btn = gr.Button(
        "✨ Explain My Question",
        variant="primary"
    )

    answer = gr.Markdown(label="Your AI Explanation")

    explain_btn.click(
        fn=study_assistant_ui,
        inputs=question,
        outputs=answer
    )

    gr.Markdown("---")
    gr.Markdown("Made with ❤️ using Groq AI")


if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "10000")),
        share=False
    )
