import gradio as gr
import random
from main import llm
from graph import Graph
from utils import output_parser
import time

# with gr.Blocks() as demo:
#     gr.Markdown("# welcome to news retreiver")
#     chatbot = gr.Chatbot(type="messages")
#     msg = gr.Textbox(elem_classes="input")
#     clear = gr.ClearButton([msg, chatbot], variant='secondary')

#     def response(message, chat_history):
#         ai_response = Graph.invoke(input={"messages": message})[
#             "messages"][-1]
#         chat_history.append({"role": "user", "content": message})
#         chat_history.append(
#             {"role": "assistant", "content": ai_response.content})
#         return "", chat_history
#     msg.submit(response, [msg, chatbot], [msg, chatbot])


def message(message, history):
    try:
        history.append({"role": "user", "content": message})
        graph_message = Graph.invoke(input={"messages": message})

        ai_response = graph_message["messages"][-1].content
        print(ai_response, type(ai_response))  # debug

        history.append({"role": "user", "content": ai_response})
        yield history[-1]["content"]
    except Exception as e:
        print(e)


demo = gr.ChatInterface(
    message,
    title="News retreiver",
    # theme=gr.Theme(primary_hue=gr.themes.colors.cyan,
    #                secondary_hue=gr.themes.colors.violet, neutral_hue=gr.themes.colors.stone),
    theme=gr.themes.Ocean(primary_hue=gr.themes.colors.blue,
                          font=gr.themes.GoogleFont('Open Sans')),
    type="messages",
    flagging_mode='manual',
    flagging_options=["like", "Spam", "Inappropriate", "Other"],
    save_history=True
)
demo.launch()
