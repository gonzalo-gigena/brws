import os


class DEBUG:
    DEBUG = True
    endpoint = None
    base_url = None
    file_path = None

    def __init__(self, endpoint, base_url):
        self.endpoint = endpoint
        self.base_url = base_url

    def get_content(self):
        contents = None
        if self.DEBUG:

            directory_name = "debug_storage"
            file_name = "{}.txt".format(
                '-'.join(self.endpoint.split('/'))
            )

            file_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), directory_name
            )

            if not os.path.exists(file_path):
                os.makedirs(file_path)
            self.file_path = os.path.join(file_path, file_name)
        
            #print(self.file_path)
            if os.path.isfile(self.file_path):
                contents = 'hola'
                #f = open(self.file_path, "r")
                #contents = f.read()
                #f.close()

        return contents

    def save_content(self, content):
        if self.DEBUG:
            f = open(self.file_path, "w")
            f.write(content)
            f.close()
