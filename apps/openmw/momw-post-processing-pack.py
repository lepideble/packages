import collections.abc

from lib.model import Archive
from lib.provider import gitlab
from lib.updater import Updater


project = 'modding-openmw/momw-post-processing-pack'


class MOMWPostProcessingPackUpdater(Updater):
    def get_implementations(self) -> collections.abc.Iterable[dict]:
        tags = gitlab.get_tags(project)
        packages = gitlab.get_packages(project)

        for tag in tags:
            version = tag['name']
            released = tag['created_at'][0:10] if tag['created_at'] else None

            package = next((package for package in packages if package['version'] == version))

            package_files = gitlab.get_package_files(project, package['id'])
            package_file = next((package_file for package_file in package_files if package_file['file_name'] == 'momw-post-processing-pack.zip'))

            if released is None:
                released = package_file['created_at'][0:10]

            package_url = f'https://gitlab.com/{project}/-/package_files/{package_file['id']}/download'

            yield {
                'archive': [Archive(href=package_url, size=package_file['size'], type_value='application/zip')],
                'released': released,
                'version': version,
            }


if __name__ == '__main__':
    from lib.util import run

    run(MOMWPostProcessingPackUpdater, 'openmw/momw-post-processing-pack')
