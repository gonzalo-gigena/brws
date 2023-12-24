import os
from urllib.parse import quote_plus
from hashlib import md5


class DEBUG:
    DEBUG = True
    endpoint = None
    parameters = None
    base_url = None
    file_path = None
    url = None

    def __init__(self, endpoint, parameters, base_url):
        self.endpoint = endpoint
        self.parameters = parameters
        self.base_url = base_url

    def get_content(self):
        contents = None
        if self.DEBUG:
            print("DEBUG MODE")

            # Sort parameters by key... for some reason this matters for some requests...
            self.parameters = sorted(self.parameters.items(), key=lambda kv: kv[0])

            directory_name = "debug_storage"
            parameter_string = "&".join(
                "{}={}".format(key, "" if val is None else quote_plus(str(val)))
                for key, val in self.parameters
            )
            self.url = "{}?{}".format(self.base_url, parameter_string)
            print(self.url)
            file_name = "{}-{}.txt".format(
                '-'.join(self.endpoint.split('/')), md5(parameter_string.encode("utf-8")).hexdigest()
            )

            file_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), directory_name
            )

            if not os.path.exists(file_path):
                os.makedirs(file_path)
            self.file_path = os.path.join(file_path, file_name)

            print(self.file_path)
            if os.path.isfile(self.file_path):
                f = open(self.file_path, "r")
                contents = f.read()
                f.close()
                print("loading from file...")

            return contents

    def save_content(self, content):
        if self.DEBUG:
            f = open(self.file_path, "w")
            f.write(content)
            f.close()
