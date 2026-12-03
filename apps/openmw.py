import collections, posixpath, re, urllib

from lib.model import Archive, Command, Stability
from lib.provider import github
from lib.updater import Updater


def get_version_from_release(release):
    version = release['tag_name'].removeprefix('openmw-')

    # Fix 0.*.0-rc* versions
    match = re.fullmatch('([0-9]+)-rc([0-9]+)', version)
    if match:
        version = f'0.{match.group(1)}.0-rc{match.group(2)}'

    return version


def get_extract_from_archive_url(archive_url):
    basename = posixpath.basename(urllib.parse.urlsplit(archive_url).path)

    if basename == 'openmw-0.49.0-Linux-64BitRC2.tar.gz':
        return 'openmw-0.49.0-Linux-64BitRC2-qt6'

    if basename == 'OpenMW-0.52.0-RC1-Linux-x86_64.tar.xz':
        return None

    if basename == 'OpenMW-0.52.0-RC2-Linux-x86_64.tar.xz':
        return None

    return basename.removesuffix('.tar.gz')
    

class OpenMWUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        for release in reversed(github.get_releases('OpenMW/openmw')):
            asset = next((asset for asset in release['assets'] if '-Linux-' in asset['name'] and '-debug' not in asset['name']), None)

            if asset is None:
                continue

            yield {
                'archive': [Archive(href=asset['browser_download_url'], extract=get_extract_from_archive_url(asset['browser_download_url']), size=asset['size'])],
                'command': [
                    Command(name='run', path='openmw'),
                    Command(name='cs', path='openmw-cs'),
                    Command(name='launcher', path='openmw-launcher'),
                ],
                'machine': 'x86_64',
                'os': 'Linux',
                'released': release['published_at'][0:10],
                'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                'version': get_version_from_release(release),
            }


if __name__ == '__main__':
    from lib.util import run

    run(OpenMWUpdater, 'openmw')
