import gradio  as gr

def great(name):
    return f"Hello {name}"

demo=gr.Interface(
    fn=great,
    inputs="text",
    outputs="text"
)

demo.launch(share=True)