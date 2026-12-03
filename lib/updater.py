import abc, collections

from .feed import Feed
from .model import Implementation

class Updater(abc.ABC):
    feed: Feed

    def __init__(self, feed: Feed):
        self.feed = feed

    def update(self):
        existing_ids = set(implementation.id for implementation in self.feed.list_implementations())

        for data in self.get_implementations():
            version = data['version']
            os = data.pop('os', '*')
            machine = data.pop('machine', '*')

            id = '-'.join(part for part in (version, os, machine) if part != '*')

            if id in existing_ids:
                continue

            data['id'] = id

            if os != '*' or machine != '*':
                data['arch'] = f'{os}-{machine}'

            self.feed.add_implementation(Implementation(**data))

    @abc.abstractmethod
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        pass
