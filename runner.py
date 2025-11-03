import time
import sys
from gui.gui_destination_selector import start_folder_selection
from gui.gui_main_circle import NoteItUpApp
from doc_task.text_extractor import Text_Extract
from doc_task.operation import apply_operation
from appdata import Appdata


if __name__ == "__main__":

    # Making Appdata object to save the file/folder loc. and also used to keep the state 
    app_data = Appdata()

    # 1. Folder → File selection sequence
    start_folder_selection(app_data)

    print(app_data.get_file_name(), app_data.get_folder_path() )

    # 2. Check if folder/file was set
    if not app_data.get_folder_path() or not app_data.get_file_name():
        print("No folder/file selected. Exiting...")
        sys.exit(0)

    # 3. Main loop: show GUI → handle style → run extractor → repeat
    while True:

        # gui_main_circle.py has NoteItUp class used for the main interface
        # also passed the app data to update and save the state
        app = NoteItUpApp(app_data)
        
        app.run()  # blocks until GUI destroyed

        state = app_data.get_style()

        if state == "Exit":  # user clicked X
            print("[INFO] User requested exit. Exiting loop.")
            break
        
        text = Text_Extract()
        if text is None : continue 

        if state == "YT":

            """Handle YT button click using Extractor for text."""
            from gui.yt_handler import handle_yt_from_text

            # Pass text to YT handler if available
            handle_yt_from_text(app_data,text.strip())

        else:
            # if none of the above state, then the callback is for appending the text so apply_operation used
            apply_operation(app_data, text, state)
