import collections

from .digest import compute_digest
from .model import Command, Group, Implementation, Interface, ManifestDigest
from .xml import dump, parse


def _find_group(groups: list[Group], implementation: Implementation, arch: None | str = None, commands: list[Command] = []) -> Group | None:
    for group in groups:
        group_arch = group.arch if group.arch is not None else arch
        group_commands = [*commands, *group.command]

        child_group = _find_group(group.group, implementation, group_arch, group_commands)
        if child_group is not None:
            return child_group

        if group_arch == implementation.arch and group_commands == implementation.command:
            return group

    return None


def _list_implementations(element: Group | Interface) -> collections.abc.Iterable[Implementation]:
    for group in element.group:
        yield from _list_implementations(group)
    for implementation in element.implementation:
        yield implementation


def _get_manifest_digest(implementation: Implementation) -> ManifestDigest:
    if len(implementation.manifest_digest) == 1:
        return implementation.manifest_digest[0]
    if len(implementation.archive) == 1:
        return compute_digest(implementation.archive[0])
    raise Exception('No digest source found')


class Feed:
    path: str
    interface: Interface

    def __init__(self, path: str):
        self.path = path
        self._read()

    def list_implementations(self):
        return _list_implementations(self.interface)

    def add_implementation(self, implementation: Implementation):
        group = _find_group(self.interface.group, implementation)

        if group is None:
            self.interface.group.append(group := Group(
                arch=implementation.arch,
                command=implementation.command,
            ))

        # Recreate implementation without what is already in the group and complete missing fields
        group.implementation.append(Implementation(
            archive=implementation.archive,
            file=implementation.file,
            id=implementation.id,
            manifest_digest=[_get_manifest_digest(implementation)],
            released=implementation.released,
            stability=implementation.stability,
            version=implementation.version,
        ))

        self._write()

    def _read(self):
        try:
            with open(self.path, 'r') as file:
                self.interface = parse(file)
        except FileNotFoundError:
            self.interface = Interface()

    def _write(self):
        with open(self.path, 'w') as file:
            file.write(dump(self.interface).read())
