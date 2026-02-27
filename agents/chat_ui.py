# ensure project root is on sys.path so top-level packages import correctly
import os
import sys

# Add repo root (one level up from agents/) to sys.path when running script directly
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# # 1. 🚀 FIND THE HOUSE (The root forge-guard folder)
# # This gets the folder where chat_ui.py lives, then goes UP one level.
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# # 2. 🔑 UNLOCK THE DOORS
# if BASE_DIR not in sys.path:
#     sys.path.insert(0, BASE_DIR) # Put it at the very top of the list

# # 3. 🔍 DEBUG CHECK (Only prints if there is a fail)
# try:
#     from memory.vector_store import ask_memory
#     print("✅ Local AMD Memory Linked Successfully.")
# except ImportError as e:
#     print(f"❌ PATH ERROR: {e}")
#     print(f"I am looking in: {BASE_DIR}")
#     print("Contents of that folder are:", os.listdir(BASE_DIR))
#     sys.exit(1)

# def start_chat():
#     print("\n" + "="*45)
#     print("🤖 AMD FORGE-CHAT: REPOSITORY INTELLIGENCE")
#     print("="*45)
#     print("Connected to Local Vector DB. Type 'exit' to quit.")
    
#     while True:
#         query = input("\n👤 Developer: ")
#         if query.lower() in ['exit', 'quit']:
#             break
            
#         results = ask_memory(query)
        
#         if results:
#             print("\n🤖 Forge-Guard Analysis:")
#             for i, doc in enumerate(results):
#                 source = doc.metadata.get('file', 'Unknown')
#                 print(f"--- [Result {i+1}] Source: {source} ---")
#                 print(f"{doc.page_content[:300]}...\n")
#         else:
#             print("❌ No matching context found. Try a different question!")

# if __name__ == "__main__":
#     start_chat()
from textual import work # Add this import
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Input, RichLog
from textual.containers import Vertical
from orchestrator import Orchestrator

class ChatApp(App):
    def compose(self) -> ComposeResult:
        yield Header()
        # Rename self.log to self.chat_log
        self.chat_log = RichLog() 

        yield Vertical(
            self.chat_log,
            Input(placeholder="Ask anything...")
        )
        yield Footer()

    def on_mount(self):
        # initialize the orchestrator and print a welcome message
        self.agent = Orchestrator()
        self.chat_log.write("🚀 ForgeGuard AI Ready")

    @work(thread=True)
    async def on_input_submitted(self, event):
        # called when the user hits Enter in the Input widget
        prompt = event.value
        self.chat_log.write(f"\nYou: {prompt}")
        # log debug info to the textual console if needed
        self.log(f"DEBUG: Starting agent run for prompt: {prompt}")

        # clear the input field immediately so the UI stays responsive
        event.input.value = ""

        # run the agent in the background and direct output to the chat log
        self.agent.run(prompt, output_widget=self.chat_log)

        self.log("DEBUG: Agent run completed")
if __name__ == "__main__":

    app = ChatApp()
    app.run()