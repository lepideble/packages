import collections.abc

from lib.model import Archive, Command, Stability
from lib.provider import github
from lib.updater import Updater


class ArchipelagoUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        for release in reversed(github.get_releases('ArchipelagoMW/Archipelago')):
            asset = next(asset for asset in release['assets'] if asset['name'].endswith('linux-x86_64.tar.gz'))

            yield {
                'archive': [Archive(href=asset['browser_download_url'], extract='Archipelago', size=asset['size'])],
                'command': [
                    Command(name='run', path='ArchipelagoLauncher'),
                    Command(name='adventure-client', path='ArchipelagoAdventureClient'),
                    Command(name='ahit-client', path='ArchipelagoAHITClient'),
                    Command(name='biz-hawk-client', path='ArchipelagoBizHawkClient'),
                    Command(name='checks-finder-client', path='ArchipelagoChecksFinderClient'),
                    Command(name='generate', path='ArchipelagoGenerate'),
                    Command(name='kh1-client', path='ArchipelagoKH1Client'),
                    Command(name='kh2-client', path='ArchipelagoKH2Client'),
                    Command(name='links-awakening-client', path='ArchipelagoLinksAwakeningClient'),
                    Command(name='lttp-adjuster', path='ArchipelagoLttPAdjuster'),
                    Command(name='mmbn3-client', path='ArchipelagoMMBN3Client'),
                    Command(name='oot-adjuster', path='ArchipelagoOoTAdjuster'),
                    Command(name='oot-client', path='ArchipelagoOoTClient'),
                    Command(name='server', path='ArchipelagoServer'),
                    Command(name='sni-client', path='ArchipelagoSNIClient'),
                    Command(name='starcraft2-Client', path='ArchipelagoStarcraft2Client'),
                    Command(name='text-client', path='ArchipelagoTextClient'),
                    Command(name='undertale-client', path='ArchipelagoUndertaleClient'),
                    Command(name='zelda1-client', path='ArchipelagoZelda1Client'),
                    Command(name='zillion-client', path='ArchipelagoZillionClient'),
                ],
                'machine': 'x86_64',
                'os': 'Linux',
                'released': release['published_at'][0:10],
                'stability': Stability.TESTING if release['prerelease'] else Stability.STABLE,
                'version': release['tag_name'],
            }


if __name__ == '__main__':
    from lib.util import run

    run(ArchipelagoUpdater, 'archipelago')
