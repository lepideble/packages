import json, urllib


def _get(url: str):
    return json.loads(urllib.request.urlopen(url).read())


def get_releases(repo: str):
    return _get(f'https://api.github.com/repos/{repo}/releases')
