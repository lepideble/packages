import base64, hashlib, subprocess

from .download import download
from .model import Archive, ManifestDigest, RetrievalMethod


def compute_digest(retrival_method: RetrievalMethod) -> ManifestDigest:
    if isinstance(retrival_method, Archive):
        with download(retrival_method.href) as file:
            args = ['0install', 'digest', '--algorithm=sha256new', file.name]
            if retrival_method.extract is not None:
                args.append(retrival_method.extract)

            output = subprocess.check_output(args, encoding='utf-8')
            digest = output.removeprefix('sha256new_').removesuffix('\n')

            return ManifestDigest(sha256new=digest)

    raise Exception('Unsuported retrival_method')


def _create_manifest(content: dict, prefix: str = '') -> str:
    manifest = ''

    for name, data in sorted(content.items()):
        if data['type'] == 'file':
            manifest += f'{'X' if data['executable'] else 'F'} {data['sha256']} {data['mtime']} {data['size']} {name}\n'

    for name, data in sorted(content.items()):
        if data['type'] == 'directory':
            manifest += f'D {prefix}/{name}\n'
            manifest += _create_manifest(data['content'], f'{prefix}/{name}')

    return manifest


def create_digest(content: dict[str]) -> ManifestDigest:
    hash = hashlib.sha256(_create_manifest(content).encode())
    digest = base64.b32encode(hash.digest()).decode().rstrip('=')

    return ManifestDigest(sha256new=digest)
