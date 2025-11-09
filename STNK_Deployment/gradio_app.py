import os
import faulthandler

faulthandler.enable(all_threads=True, file=None)
os.environ["CUDA_VISIBLE_DEVICES"]=""

if __name__ == "__main__":

    import multiprocessing as mp
    mp.set_start_method("spawn", force=True)
    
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
            ["./examples/Image_8919.jpg"],
            ["./examples/image_45.jpg"],
            ["./examples/image_541.jpg"]
        ]
    )

    # Launch the interface on specified host and port with public link enabled
    iface.launch(server_name="0.0.0.0", server_port=7860)