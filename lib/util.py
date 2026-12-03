import os, sys

from .feed import Feed


root = os.path.dirname(os.path.dirname(__file__))


def run(Updater, name):
    _, command, *args = sys.argv

    match command:
        case 'update':
            Updater(Feed(os.path.join(root, 'feeds', f'{name}.xml'))).update()
        case _:
            raise Exception(f'Unknow subcomand: {command}')
