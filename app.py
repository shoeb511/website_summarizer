import gradio as gr
from summarizer import summarize

gr.Interface(
    fn=summarize,
    inputs=gr.Textbox(label="website url"),
    outputs=gr.Markdown(label="summary"),
    title="AI powered website summarizer",
).launch(share=True)
