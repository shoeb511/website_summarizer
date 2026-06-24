import gradio as gr
from summerizer_using_langchain import summarize

gr.Interface(
    fn=summarize,
    inputs=gr.Textbox(label="website url"),
    outputs=gr.Markdown(label="summary"),
    title="AI powered website summarizer",
).launch(share=True)


