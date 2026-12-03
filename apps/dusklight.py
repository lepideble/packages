import collections

from lib.digest import create_digest
from lib.model import Archive, Command, File, Stability
from lib.provider import github
from lib.updater import Updater


archs = (
    ('Linux', 'x86_64', '-linux-x86_64.AppImage', 'Dusklight.AppImage', True),
    ('Windows', 'x86_64', '-win32-x86_64.zip', 'dusklight.exe', False),
)


class DusklightUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        for release in reversed(github.get_releases('TwilitRealm/dusklight')):
            version = release['tag_name'].removeprefix('v').replace('rc.', 'rc')

            for (os, machine, file_suffix, command_path, is_file) in archs:
                asset = next((asset for asset in release['assets'] if asset['name'].endswith(file_suffix)), None)

                if asset is None:
                    continue

                yield {
                    'archive': [Archive(href=asset['browser_download_url'], size=asset['size'])] if not is_file else [],
                    'command': [Command(name='run', path=command_path)],
                    'file': [File(dest=command_path, executable=True, href=asset['browser_download_url'], size=asset['size'])] if is_file else [],
                    'machine': machine,
                    'manifest_digest': [create_digest({command_path: {'type': 'file', 'executable': True, 'sha256': asset['digest'].removeprefix('sha256:'), 'mtime': 0, 'size': asset['size']}})] if is_file else [],
                    'os': os,
                    'released': release['published_at'][0:10],
                    'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                    'version': version,
                }


if __name__ == '__main__':
    from lib.util import run

    run(DusklightUpdater, 'dusklight')
