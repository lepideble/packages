import collections

from lib.model import Archive, Command, Stability
from lib.provider import github
from lib.updater import Updater


archs = (
    ('Linux', 'x86_64', '-Linux.zip', '2ship.appimage'),
    ('Windows', 'x86_64', '-Win64.zip', '2ship.exe'),
)


class TwoShipTwoHarkinianUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        for release in reversed(github.get_releases('2ship2harkinian/2ship2harkinian')):
            for (os, machine, file_suffix, command_path) in archs:
                asset = next(asset for asset in release['assets'] if asset['name'].endswith(file_suffix))

                yield {
                    'archive': [Archive(href=asset['browser_download_url'], size=asset['size'])],
                    'command': [Command(name='run', path=command_path)],
                    'machine': machine,
                    'os': os,
                    'released': release['published_at'][0:10],
                    'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                    'version': release['tag_name'],
                }


if __name__ == '__main__':
    from lib.util import run

    run(TwoShipTwoHarkinianUpdater, '2-ship-2-harkinian')
