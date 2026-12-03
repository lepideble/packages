import collections

from lib.model import Archive, Command, Runner, Stability
from lib.provider import github
from lib.updater import Updater


class APProxyUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        runner = Runner(interface='https://apps.0install.net/javascript/node.xml', version_attribute='22.18.0..')

        for release in reversed(github.get_releases('lepideble/ap-proxy')):
            asset = next(asset for asset in release['assets'] if asset['name'] == 'APProxy.tar.gz')

            yield {
                'archive': [Archive(href=asset['browser_download_url'], size=asset['size'])],
                'command': [Command(name='run', path='index.ts', runner=[runner])],
                'released': release['published_at'][0:10],
                'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                'version': release['tag_name'].removeprefix('v'),
            }


if __name__ == '__main__':
    from lib.util import run

    run(APProxyUpdater, 'ap-proxy')
