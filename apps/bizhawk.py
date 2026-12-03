import collections, posixpath, re

from lib.model import Archive, Command, Environment, EnvironmentMode, Runner, Stability
from lib.provider import github
from lib.updater import Updater


class BizHawkUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        linux_command = Command(
            arg=['--config=${HOME}/.config/bizhawk.json'],
            environment=[
                Environment(name='LD_LIBRARY_PATH', insert='dll', mode=EnvironmentMode.APPEND),
                Environment(name='LD_LIBRARY_PATH', insert='', mode=EnvironmentMode.APPEND),
                Environment(name='MONO_CRASH_NOFILE', value='1', mode=EnvironmentMode.REPLACE),
                Environment(name='MONO_WINFORMS_XIM_STYLE', value='disabled', mode=EnvironmentMode.REPLACE),
            ],
            name='run',
            path='EmuHawk.exe',
            runner=[Runner(interface='https://apps.0install.net/dotnet/mono.xml')],
        )
        windows_command = Command(name='run', path='EmuHawk.exe')

        for release in reversed(github.get_releases('TASEmulators/BizHawk')):
            linux_asset = next((asset for asset in release['assets'] if re.match(r"BizHawk-(.+)-linux-x64.tar.gz", asset['name']) or re.match(r"BizHawk-(.+)-linux.tar.gz", asset['name'])), None)
            windows_asset = next((asset for asset in release['assets'] if re.match(r"BizHawk-(.+)-win-x64.zip", asset['name'])), None)

            if linux_asset is not None:
                extract = None if release['tag_name'] in ('2.6.3', '2.8-rc1', '2.8', '2.9-rc1', '2.9-rc2', '2.9-rc3', '2.9.1', '2.10-rc1', '2.10') else posixpath.basename(linux_asset['name']).removesuffix('.tar.gz')

                yield {
                    'archive': [Archive(href=linux_asset['browser_download_url'], extract=extract, size=linux_asset['size'])],
                    'command': [linux_command],
                    'machine': 'x86_64',
                    'os': 'Linux',
                    'released': release['published_at'][0:10],
                    'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                    'version': release['tag_name'],
                }

            if windows_asset is not None:
                yield {
                    'archive': [Archive(href=windows_asset['browser_download_url'], size=windows_asset['size'])],
                    'command': [windows_command],
                    'machine': 'x86_64',
                    'os': 'Windows',
                    'released': release['published_at'][0:10],
                    'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                    'version': release['tag_name'],
                }


if __name__ == '__main__':
    from lib.util import run

    run(BizHawkUpdater, 'bizhawk')
