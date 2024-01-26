import os

from brws.library.errors import EmptyContent

class Storage:
    __DIRECTORY_NAME = 'storage'

    def __init__(self, endpoint, output):
        self.endpoint = endpoint
        self.output = output
        name = '-'.join(self.endpoint.split('/'))
        self.__file_name = f'{name}.txt'
        self.__file_path = self._create_directory()

    def _create_directory(self):
        file_path = os.path.join(self.output, self.__DIRECTORY_NAME)
        if not os.path.exists(file_path):
            os.makedirs(file_path)
        return os.path.join(file_path, self.__file_name)

    def get(self):
        contents = None
        if os.path.isfile(self.__file_path):
            with open(self.__file_path, 'r', encoding="utf-8") as f:
                contents = f.read()
            if contents is None or len(contents) == 0:
                raise EmptyContent(True)
        return contents

    def save(self, content):
        if content is None or len(content) == 0:
            raise EmptyContent(False)
        with open(self.__file_path, 'w', encoding="utf-8") as f:
            f.write(content)
