import io

from xsdata.formats.dataclass.context import XmlContext
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.parsers.config import ParserConfig
from xsdata.formats.dataclass.serializers import XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig

from .model import Interface


def parse(file) -> Interface:
    config = ParserConfig()
    context = XmlContext()
    parser = XmlParser(context=context, config=config)
    parser = XmlParser()

    return parser.parse(file, Interface)


def dump(interface: Interface):
    config = SerializerConfig(ignore_default_attributes=True, indent='    ')
    context = XmlContext()
    serializer = XmlSerializer(context=context, config=config)

    return io.StringIO(serializer.render(interface, ns_map={None: "http://zero-install.sourceforge.net/2004/injector/interface"}))
