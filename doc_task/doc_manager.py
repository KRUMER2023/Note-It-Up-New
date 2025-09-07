# doc_manager.py
from docx import Document
import os
import saveNames

current_doc = None
current_path = None

def create_docx(path: str):
    """
    Create an empty .docx at `path`, set current_doc/current_path and return Document.
    """
    global current_doc, current_path
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    doc = Document()
    doc.save(path)
    current_doc = doc
    current_path = path
    return current_doc

def open_docx(path: str = None):
    """
    Open an existing docx and return the Document object.
    If path is None, uses saveNames (folder + dname). Raises on missing file.
    Also sets current_doc/current_path.
    """
    global current_doc, current_path

    # if no explicit path provided, construct from saveNames
    if path is None:
        folder = saveNames.get_folder()
        dname = saveNames.get_dname()
        if not folder and not dname:
            raise ValueError("No path provided and saveNames has no folder/dname set.")
        # if dname is an absolute path, accept it
        if dname and os.path.isabs(dname):
            path = dname
        else:
            if not dname:
                raise ValueError("saveNames.get_dname() is empty.")
            path = os.path.join(folder, dname)

    if not os.path.isfile(path):
        raise FileNotFoundError(f"{path} does not exist.")

    doc = Document(path)
    current_doc = doc
    current_path = path
    return doc

def save_docx(path: str = None):
    """
    Save current_doc to current_path (or to `path` if provided).
    """
    global current_doc, current_path
    if path is None:
        path = current_path
    if current_doc and path:
        current_doc.save(path)
        current_path = path
    else:
        raise ValueError("No document is open to save or path is not defined.")


