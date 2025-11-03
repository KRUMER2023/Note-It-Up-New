class Appdata:
    def __init__(self):
        self.__file_loc = ""
        self.__folder_path = ""
        self.__style = ""

    def set_file_name(self, file_loc):
        self.__file_loc = file_loc
    
    def set_folder_path(self, folder_path):
        self.__folder_path = folder_path
    
    def set_style(self, style):
        self.__style = style
    

    def get_file_name(self):
        return self.__file_loc
    
    def get_folder_path(self):
        return self.__folder_path
    
    def get_style(self):
        return self.__style
    
#todo

# yt search le liye , text ko appdata me save karna or root ko destory kar na hai
# style buttons to press karne pe 