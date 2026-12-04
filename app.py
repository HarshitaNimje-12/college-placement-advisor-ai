import gradio as gr
from transformers import pipeline

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"

# Load instruction-tuned text-generation model
chatbot = pipeline("text-generation", model=MODEL_ID)


def chat_response(user_input: str) -> str:
    if not user_input or not user_input.strip():
        return "Please enter a question about interviews, resumes, or placements."

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful college placement advisor giving clear, "
                "structured, and practical career and mock-interview tips."
            ),
        },
        {"role": "user", "content": user_input.strip()},
    ]

    result = chatbot(messages, max_new_tokens=180, do_sample=True, temperature=0.7)
    reply = result[0]["generated_text"][-1]["content"].strip()
    return f"Hello! As your College Placement Advisor, here is my tip:\n\n{reply}"


iface = gr.Interface(
    fn=chat_response,
    inputs=gr.Textbox(
        lines=2,
        placeholder="Ask about HR/technical interviews, resume bullet points, or placements...",
        label="Your Question",
    ),
    outputs=gr.Textbox(lines=8, label="Placement Advisor Response"),
    title="College Placement Advisor AI",
    description="Ask practical questions before your mock interview or placement drive.",
)

if __name__ == "__main__":
    iface.launch()