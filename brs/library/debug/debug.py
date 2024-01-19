import os

from brs.library.errors import EmptyContent

class DEBUG:
    __DIRECTORY_NAME = 'debug_storage'

    def __init__(self, endpoint):
        self.endpoint = endpoint
        self.__file_name = "{}.txt".format('-'.join(self.endpoint.split('/')))
        self.__file_path = self._create_directory()
    
    def _create_directory(self):
        file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), self.__DIRECTORY_NAME)
        if not os.path.exists(file_path):
            os.makedirs(file_path)
        return os.path.join(file_path, self.__file_name)

    def get_content(self):
        contents = None
        if os.path.isfile(self.__file_path):
            with open(self.__file_path, "r") as f:
                contents = f.read()
            if contents is None or len(contents) == 0:
                raise EmptyContent(True)
        return contents

    def save_content(self, content):
        if content is None or len(content) == 0:
            raise EmptyContent(False)
        with open(self.__file_path, "w") as f:
            f.write(content)
