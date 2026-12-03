import json, urllib


def _get(url: str):
    return json.loads(urllib.request.urlopen(url).read())


def get_tags(project: str):
    return _get(f'https://gitlab.com/api/v4/projects/{urllib.parse.quote(project, safe='')}/repository/tags')


def get_packages(project: str):
    return _get(f'https://gitlab.com/api/v4/projects/{urllib.parse.quote(project, safe='')}/packages?sort=desc')


def get_package_files(project: str, package_id: str):
    return _get(f'https://gitlab.com/api/v4/projects/{urllib.parse.quote(project, safe='')}/packages/{package_id}/package_files')
