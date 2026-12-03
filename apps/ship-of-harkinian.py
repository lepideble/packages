import collections

from lib.digest import create_digest
from lib.model import Archive, Command, File, Stability
from lib.provider import github
from lib.updater import Updater


archs = (
    ('Linux', 'x86_64', '.appimage', 'soh.appimage', True),
    ('Windows', 'x86_64', '-Win64.zip', 'soh.exe', False),
)


class ShipOfHarkinianUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        for release in reversed(github.get_releases('HarbourMasters/Shipwright')):
            version = release['tag_name'].split('.')
            # Ignore non-numeric versions
            if not version[0].isnumeric() or not version[1].isnumeric():
                continue
            # Ignore versions before 9.3.0 because they have the .appimage in a .zip
            if (int(version[0]), int(version[1])) < (9, 3):
                continue

            for (os, machine, file_suffix, command_path, is_file) in archs:
                asset = next(asset for asset in release['assets'] if asset['name'].endswith(file_suffix))

                yield {
                    'archive': [Archive(href=asset['browser_download_url'], size=asset['size'])] if not is_file else [],
                    'command': [Command(name='run', path=command_path)],
                    'file': [File(dest=command_path, executable=True, href=asset['browser_download_url'], size=asset['size'])] if is_file else [],
                    'machine': machine,
                    'manifest_digest': [create_digest({command_path: {'type': 'file', 'executable': True, 'sha256': asset['digest'].removeprefix('sha256:'), 'mtime': 0, 'size': asset['size']}})] if is_file else [],
                    'os': os,
                    'released': release['published_at'][0:10],
                    'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                    'version': release['tag_name'],
                }


if __name__ == '__main__':
    from lib.util import run

    run(ShipOfHarkinianUpdater, 'ship-of-harkinian')
