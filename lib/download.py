import posixpath, tempfile, urllib


EXT_MAPPING = {
    'application/x-compressed-tar': '.tar.gz',
    'application/x-tar': '.tar',
    'application/zip': '.zip',
}


class Write:
    def __init__(self, suffix, response):
        self.file = tempfile.NamedTemporaryFile(suffix=suffix)
        self.response = response

    def __enter__(self):
        file = self.file.__enter__()
        response = self.response.__enter__()

        file.write(response.read())

        return file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.__exit__(exc_type, exc_value, traceback)
        self.response.__exit__(exc_type, exc_value, traceback)


def download(url):
    response = urllib.request.urlopen(url)

    content_type = response.headers.get_content_type()

    if content_type in EXT_MAPPING:
        suffix = EXT_MAPPING[content_type]
    else:
        suffix = posixpath.basename(urllib.parse.urlsplit(url).path)

    return Write(suffix=suffix, response=response)
