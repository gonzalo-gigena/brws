import os


class DEBUG:
    DEBUG = True
    file_path = None
    directory_name = 'debug_storage'

    def __init__(self, endpoint, base_url, rewrite):
        self.endpoint = endpoint
        self.base_url = base_url
        self.rewrite = rewrite

        file_name = "{}.txt".format(
            '-'.join(self.endpoint.split('/'))
        )

        file_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), self.directory_name
        )

        if not os.path.exists(file_path):
            os.makedirs(file_path)
        self.file_path = os.path.join(file_path, file_name)
        
    def get_content(self):
        contents = None
        
        if self.rewrite:
            return contents
        
        if self.DEBUG:
            if os.path.isfile(self.file_path):
                f = open(self.file_path, "r")
                contents = f.read()
                f.close()

        return contents

    def save_content(self, content):
        if self.DEBUG or self.rewrite:
            if content is None or len(content) == 0:
                raise Exception("No content to save")
            f = open(self.file_path, "w")
            f.write(content)
            f.close()
