import gradio as gr
from calculator import calculator
from gradio.themes import Soft

gr.Interface(
    fn=calculator,
    inputs=[
        gr.Number(label="First Number"),
        gr.Radio(choices=["+", "-", "*", "/"], label="Operation"),
        gr.Number(label="Second Number"),
    ],
    outputs=gr.Number(label="Result")
).launch()