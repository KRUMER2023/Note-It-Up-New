import time
import sys
from gui.gui_destination_selector import start_folder_selection
from gui.gui_main_circle import NoteItUpApp
from doc_task import text_extractor
import saveNames
from gui import save_Style_And_Exit as state

if __name__ == "__main__":
    # 1. Folder → File selection sequence
    start_folder_selection()

    # 2. Check if folder/file was set
    if not saveNames.get_folder() or not saveNames.get_dname():
        print("No folder/file selected. Exiting...")
        sys.exit(0)

    # 3. Main loop: show GUI → handle style → run extractor → repeat
    while True:
        app = NoteItUpApp()
        app.run()  # blocks until GUI destroyed

        if state.get_ch():  # user clicked X
            print("[INFO] User requested exit. Exiting loop.")
            break

        style = state.get_style()
        if style:
            time.sleep(0.1)  # tiny delay for focus
            text_extractor.Extractor(style)
            # reset style after operation
            state.set_style("")
