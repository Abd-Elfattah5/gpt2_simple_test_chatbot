import gradio as gr
from pipline import smol_predict


with gr.Blocks(fill_height=True) as demo:
    gr.Markdown("# بورعي الصغير")

    smol_chatbot = gr.Chatbot(
        type="messages",
        placeholder="""# صبح يا دولي معاك بورعي👋\n 
### 😊 هنظبط الكلام بس انت اسال بالانجليزي""",
        # height="20vh",
        label = "بورعي الصغير",
        min_height="10vh",
        max_height="40vh",
        resizable=True,
        avatar_images=(
            None,
            "https://i.imgur.com/1XkYQ5W.png",
        ),
        layout="panel",
        show_copy_all_button=True,
        watermark="built by frontegg",
    )
    smol_chat = gr.ChatInterface(
        fn=smol_predict,
        type="messages",
        chatbot=smol_chatbot,
        autofocus=True,
        examples=["What's the smallest model?", "What's an LLM?", "Where is Smallville?"],
    )
    demo.launch(share=True)