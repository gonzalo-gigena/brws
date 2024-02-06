import os

from brws.library.errors import EmptyContent

class Storage:
    __DIRECTORY_NAME = 'storage'

    def __init__(self, endpoint, output):
        self.endpoint = endpoint
        self.__output = output
        name = '-'.join(self.endpoint.split('/'))
        self.__file_name = f'{name}.txt'
        self.__file_directory = os.path.join(self.__output, self.__DIRECTORY_NAME)
        self.__file_path = os.path.join(self.__file_directory, self.__file_name)

    def get(self):
        contents = None
        if os.path.isfile(self.__file_path):
            with open(self.__file_path, 'r', encoding="utf-8") as f:
                contents = f.read()
            if contents is None or len(contents) == 0:
                raise EmptyContent(True)
        return contents

    def save(self, content):
        if not os.path.exists(self.__file_directory):
            os.makedirs(self.__file_directory)
        if content is None or len(content) == 0:
            raise EmptyContent(False)
        with open(self.__file_path, 'w', encoding="utf-8") as f:
            f.write(content)
