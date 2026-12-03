import collections

from lib.model import Archive, Command, Stability
from lib.provider import github
from lib.updater import Updater


archs = (
    ('Linux', 'aarch64', 'APSudoku_Linux_arm64', 'APSudoku_Linux_x64'),
    ('Linux', 'x86_64', 'APSudoku_Linux_x64', 'APSudoku_Linux_x64'),
    ('Windows', 'x86_64', 'APSudoku_Win_x64', 'APSudoku_Win_x64.exe'),
)


class APSudokuUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        for release in reversed(github.get_releases('APSudoku/APSudoku')):
            for (os, machine, archive_prefix, command_path) in archs:
                names = (f'{archive_prefix}.zip', f'{archive_prefix}_{release['tag_name'].replace('.', '_')}.zip')
                asset = next((asset for asset in release['assets'] if asset['name'] in names), None)

                if asset is None:
                    continue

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

    run(APSudokuUpdater, 'ap-sudoku')
