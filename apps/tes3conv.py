import collections

from lib.model import Archive, Command, Stability
from lib.provider import github
from lib.updater import Updater


archs = (
    ('Linux', 'x86_64', 'ubuntu-latest.zip', 'tes3conv'),
    ('MacOSX', 'aarch64', 'macos-latest-arm64.zip', 'tes3conv'),
    ('MacOSX', 'x86_64', 'macos-13-x86_64.zip', 'tes3conv'),
    ('Windows', 'x86_64', 'windows-latest.zip', 'tes3conv.exe'),
)


class TES3ConvUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        for release in reversed(github.get_releases('Greatness7/tes3conv')):
            # version 0.1.0 has a broken zip, ignoring it since it is a old release
            if release['tag_name'] == 'v0.1.0':
                continue

            for (os, machine, archive_name, command_path) in archs:
                asset = next((asset for asset in release['assets'] if asset['name'] == archive_name), None)

                if asset is None:
                    continue

                yield {
                    'archive': [Archive(href=asset['browser_download_url'], size=asset['size'])],
                    'command': [Command(name='run', path=command_path)],
                    'machine': machine,
                    'os': os,
                    'released': release['published_at'][0:10],
                    'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                    'version': release['tag_name'].removeprefix('v'),
                }


if __name__ == '__main__':
    from lib.util import run

    run(TES3ConvUpdater, 'tes3conv')
