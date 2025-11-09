import gradio as gr
from main import predict

# Gradio interface for the predict function
iface = gr.Interface(
    fn=predict,
    inputs=gr.Image(label="Input file", type="pil"),
    outputs=[
        "image",
        "text",
        gr.Textbox(label="Pretty JSON Output"),
        gr.Textbox(label="JSON Output")
    ],
    title="STNK OCR",
    examples=[
        ["./examples/Image_8919.jpg", "STNK FRONT"],
        ["./examples/image_45.jpg", "STNK BACK (Example 1)"],
        ["./examples/image_541.jpg", "STNK BACK (Example 2)"]
    ]
)

# Launch the interface on specified host and port with public link enabled
iface.launch(server_name="0.0.0.0", server_port=7860, share=True)