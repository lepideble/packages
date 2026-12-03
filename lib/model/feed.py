from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from lib.model.xml import LangValue

__NAMESPACE__ = "http://zero-install.sourceforge.net/2004/injector/interface"


@dataclass(kw_only=True)
class Category:
    """
    An application category (e.g.

    Game or Office). Used for organizing application menus.

    :ivar type_value: If no type is given, then the category is one of
        the 'Main' categories defined by the freedesktop.org menu
        specification. Otherwise, it is a URI giving the namespace for
        the category.
    :ivar content:
    """

    class Meta:
        name = "category"

    type_value: None | str = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "type": str,
                },
            ),
        },
    )


class EnvironmentMode(StrEnum):
    """
    :cvar PREPEND: The absolute path of the item is prepended to the
        current value of the variable.
    :cvar APPEND: The absolute path of the item is append to the end of
        the current value of the variable.
    :cvar REPLACE: The old value is overwritten, and the 'default'
        attribute is ignored.
    """

    PREPEND = "prepend"
    APPEND = "append"
    REPLACE = "replace"


@dataclass(kw_only=True)
class FeedElement:
    """
    :ivar if_0install_version: To make it possible to use newer features
        in a feed without breaking older versions of 0install, the
        if-0install-version attribute may be placed on any element to
        indicate that the element should only be processed by the
        specified versions of 0install. 0install versions before 1.13
        ignore this attribute and process all elements.
    :ivar other_attributes:
    """

    class Meta:
        name = "feed-element"

    if_0install_version: None | str = field(
        default=None,
        metadata={
            "name": "if-0install-version",
            "type": "Attribute",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


class Importance(StrEnum):
    """
    :cvar ESSENTIAL: A version of the dependency must be selected.
    :cvar RECOMMENDED: No version of the dependency is also an option,
        although selecting a version is preferable to not selecting one.
    """

    ESSENTIAL = "essential"
    RECOMMENDED = "recommended"


class Os(StrEnum):
    """
    :cvar ASTERISK: Any operating system
    :cvar LINUX:
    :cvar FREE_BSD:
    :cvar SOLARIS:
    :cvar MAC_OSX: MacOS X
    :cvar DARWIN: non-graphical core of MacOS X
    :cvar CYGWIN: POSIX compatibility layer on Windows
    :cvar POSIX: any POSIX-compatible system (Linux, Solaris, MacOS X,
        Cygwin, ...=
    :cvar WINDOWS: Windows 2000 or newer
    """

    ASTERISK = "*"
    LINUX = "Linux"
    FREE_BSD = "FreeBSD"
    SOLARIS = "Solaris"
    MAC_OSX = "MacOSX"
    DARWIN = "Darwin"
    CYGWIN = "Cygwin"
    POSIX = "POSIX"
    WINDOWS = "Windows"


class Stability(StrEnum):
    """
    :cvar PREFERRED: Set by user as a personal preference overriding
        other stability criteria.
    :cvar PACKAGED: Indicates that an implementation is provided as a
        package-implementation.
    :cvar STABLE: No serious problems.
    :cvar TESTING: Any new release.
    :cvar DEVELOPER: More extreme version of "testing", expected to have
        bugs.
    :cvar BUGGY: Known bugs, none security-related.
    :cvar INSECURE: Known bugs, some or all security-related.
    """

    PREFERRED = "preferred"
    PACKAGED = "packaged"
    STABLE = "stable"
    TESTING = "testing"
    DEVELOPER = "developer"
    BUGGY = "buggy"
    INSECURE = "insecure"


@dataclass(kw_only=True)
class WorkingDir:
    """
    Switches the working directory of a process on startup to a location
    within an implementation.

    Useful for supporting legacy Windows applications which do not properly
    locate their installation directory.

    :ivar src: The relative path of the directory in the implementation
        to set as the working directory. Defaults to use the root of the
        implementation if unset.
    """

    class Meta:
        name = "working-dir"

    src: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class BindingBase(FeedElement):
    """
    Bindings specify how the chosen implementation is made known to the
    running program.
    """

    class Meta:
        name = "binding-base"


@dataclass(kw_only=True)
class Constraint(FeedElement):
    """
    :ivar not_before: This is the lowest-numbered version that can be
        chosen.
    :ivar before: This version and all later versions are unsuitable.
    """

    class Meta:
        name = "constraint"

    not_before: None | str = field(
        default=None,
        metadata={
            "name": "not-before",
            "type": "Attribute",
        },
    )
    before: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Element(FeedElement):
    """
    :ivar langs: The natural language(s) which the implementation
        supports.
    :ivar arch: For platform-specific binaries, the platform for which
        the implementation was compiled, in the form os-cpu. Either the
        os or cpu part may be *, which will make it available on any OS
        or CPU.
    :ivar version: The version number of the implementation.
    :ivar version_modifier: A string to be appended to the version. The
        purpose of this is to allow complex version numbers (such as
        "1.0-rc2") in older versions of the injector.
    :ivar released: The date this implementation was made available. For
        development versions checked out from version control this
        attribute should not be present.
    :ivar stability: The default stability rating for this
        implementation.
    :ivar rollout_percentage: The percentage of users that should treat
        this as stability=stable. May only be set if stability is unset
        or testing. This can be used to perform staged rollouts.
    :ivar license: License terms (typically an SPDX license identifier
        or expression, e.g. 'MIT', 'Apache-2.0' or 'GPL-3.0-or-later';
        see https://spdx.org/licenses/).
    :ivar main: The relative path of an executable inside the
        implementation that should be executed by default when the
        interface is run. If an implementation has no main setting, then
        it cannot be executed without specifying one manually. This
        typically means that the interface is for a library.
    :ivar self_test: The relative path of an executable inside the
        implementation that can be executed to test the program. The
        program must be non-interactive (e.g. it can't open any windows
        or prompt for input). It should return with an exit status of
        zero if the tests pass. Any other status indicates failure.
    :ivar doc_dir: The relative path of a directory inside the
        implementation that contains the package's documentation. This
        is the directory that would end up inside /usr/share/doc on a
        traditional Linux system.
    """

    class Meta:
        name = "element"

    langs: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    arch: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    version: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    version_modifier: None | str = field(
        default=None,
        metadata={
            "name": "version-modifier",
            "type": "Attribute",
        },
    )
    released: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    stability: None | Stability = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rollout_percentage: None | int = field(
        default=None,
        metadata={
            "name": "rollout-percentage",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 100,
        },
    )
    license: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    main: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    self_test: None | str = field(
        default=None,
        metadata={
            "name": "self-test",
            "type": "Attribute",
        },
    )
    doc_dir: None | str = field(
        default=None,
        metadata={
            "name": "doc-dir",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ExecutableInBinding(FeedElement):
    """
    Make a chosen implementation available as an executable at runtime.

    :ivar command: The name of the command in the implementation to
        launch. If missing, 'run' is assumed.
    """

    class Meta:
        name = "executable-in-binding"

    command: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class FeedReference(FeedElement):
    """
    :ivar src: The URL or local path used to locate the feed.
    :ivar langs: The natural language(s) which the implementations in
        the feed support.
    :ivar arch: For platform-specific binaries, the platform for which
        the implementations in the feed were compiled, in the form os-
        cpu. Either the os or cpu part may be *, which will make it
        available on any OS or CPU.
    """

    class Meta:
        name = "feed-reference"

    src: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    langs: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    arch: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ForEachArg(FeedElement):
    """
    :ivar arg: A single command-line argument to be passed to an
        executable. "${item}" will be substituted with each for-each
        value. Will be automatically escaped to allow proper
        concatenation of multiple arguments containing spaces.
    :ivar item_from: The name of the environment variable to be
        expanded.
    :ivar separator: Overrides the default separator character (":" on
        POSIX and ";" on Windows).
    """

    class Meta:
        name = "for-each-arg"

    arg: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    item_from: str = field(
        metadata={
            "name": "item-from",
            "type": "Attribute",
        }
    )
    separator: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Icon(FeedElement):
    """
    :ivar href: The URL used to locate the icon.
    :ivar type_value: The MIME type of the icon. This value is case-
        insensitive.
    """

    class Meta:
        name = "icon"
        namespace = (
            "http://zero-install.sourceforge.net/2004/injector/interface"
        )

    href: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class InterfaceReference(FeedElement):
    """
    :ivar interface: The URI used to locate the interface.
    """

    class Meta:
        name = "interface-reference"

    interface: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class LocalizableString:
    class Meta:
        name = "localizable-string"

    lang: None | str | LangValue = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "type": str,
                },
            ),
        },
    )


@dataclass(kw_only=True)
class ManifestDigest(FeedElement):
    """
    A manifest digest is a means of uniquely identifying an implementation
    and verifying its contents.
    """

    class Meta:
        name = "manifest-digest"

    sha1: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sha1new: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sha256: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sha256new: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RecipeStep(FeedElement):
    class Meta:
        name = "recipe-step"


@dataclass(kw_only=True)
class RestrictionBase(FeedElement):
    """
    A reference to an interface that is restricted to specific versions
    when used.

    :ivar interface: The URI or local path used to identify the
        interface.
    :ivar os: Determines for which operating systems this dependency is
        required.
    :ivar distribution: Specifies that the selected implementation must
        be from the given distribution (e.g. Debian, RPM). The special
        value '0install' may be used to require an implementation
        provided by Zero Install (i.e. one not provided by a
        &lt;package-implementation&gt;).
    :ivar version_attribute: A more flexible alternative to
        &lt;version&gt; tags. A list of ranges, separated by "|", any of
        which may match. Each range is in the form "START..!END". The
        range matches versions where START &lt;= VERSION &lt; END. The
        start or end may be omitted. A single version number may be used
        instead of a range to match only that version, or !VERSION to
        match everything except that version.
    """

    class Meta:
        name = "restriction-base"

    interface: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    os: Os = field(
        default=Os.ASTERISK,
        metadata={
            "type": "Attribute",
        },
    )
    distribution: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    version_attribute: None | str = field(
        default=None,
        metadata={
            "name": "version",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RetrievalMethod(FeedElement):
    """
    A retrieval method is a way of getting a copy of an implementation.
    """

    class Meta:
        name = "retrieval-method"


@dataclass(kw_only=True)
class Binding(BindingBase):
    """
    Zero Install will not know how to run a program using generic bindings
    itself, but it will include them in any selections documents it
    creates, which can then be executed by your custom code.

    :ivar path: If your binding needs a path within the selected
        implementation, it is suggested that the path attribute be used
        for this. Other attributes and child elements should be
        namespaced to avoid collisions.
    :ivar command: If set Zero Install will select the given command
        within the implementation (which may cause additional
        dependencies and bindings to be selected). Otherwise, no command
        is selected.
    """

    class Meta:
        name = "binding"

    path: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    command: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CopyFrom(RecipeStep):
    """
    Copies files or directories from another implementation specified
    elsewhere in the same feed.

    :ivar id: The ID of the implementation to copy from.
    :ivar source: The source file or directory relative to the source
        implementation root as a Unix-style path; unset or empty for
        entire implementation.
    :ivar dest: The destination file or directory relative to the
        implementation root as a Unix-style path; unset or empty for
        top-level. Must be set if 'source' points to a file.
    """

    class Meta:
        name = "copy-from"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    source: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dest: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class DownloadRetrievalMethod(RetrievalMethod):
    """
    Represents a retrieval method that downloads data from the net.

    :ivar href: The URL used to locate the archive.
    :ivar size: The size of the file in bytes. The file must have the
        given size or it will be rejected.
    """

    class Meta:
        name = "download-retrieval-method"

    href: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    size: int = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class EntryPoint(FeedElement):
    """
    Associates a command with a user-friendly name and description.

    :ivar needs_terminal: If present, this element indicates that the
        command represented by this entry point requires a terminal in
        order to run. Graphical launchers should therefore execute this
        entry point in a suitable terminal emulator.
    :ivar suggest_auto_start: If present, this element indicates that
        this entry point should be offered as an auto-start candidate to
        the user.
    :ivar suggest_send_to: If present, this element indicates that this
        entry point should be offered as a candidate for the "Send To"
        context menu to the user.
    :ivar name: Localized user-friendly name for the command. If not
        present, the command attribute is used instead.
    :ivar summary: Short one-line description; the first word should not
        be upper-case unless it is a proper noun (e.g. "cures all
        ills").
    :ivar description: Full description, which can be several paragraphs
        long.
    :ivar icon: An icon representing the application. Used in the
        Catalog GUI as well as for desktop icons, menu entries, etc..
    :ivar splash_screen: A splash screens Zero Install can display
        during downloads, etc. for better branding.
    :ivar other_element:
    :ivar command: The name of the command this entry point represents.
    :ivar binary_name: The canonical name of the binary supplying the
        command (without file extensions). This is used to suggest
        suitable alias names.
    :ivar app_id: The Application User Model ID; used by Windows to
        associate shortcuts and pinned taskbar entries with running
        processes. May not be longer than 128 characters and may not
        contain whitespace.
    """

    class Meta:
        name = "entry-point"

    needs_terminal: list[str] = field(
        default_factory=list,
        metadata={
            "name": "needs-terminal",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    suggest_auto_start: list[str] = field(
        default_factory=list,
        metadata={
            "name": "suggest-auto-start",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    suggest_send_to: list[str] = field(
        default_factory=list,
        metadata={
            "name": "suggest-send-to",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    name: list[LocalizableString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    summary: list[LocalizableString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    description: list[LocalizableString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    icon: list[Icon] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    splash_screen: list[Icon] = field(
        default_factory=list,
        metadata={
            "name": "splash-screen",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    command: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    binary_name: None | str = field(
        default=None,
        metadata={
            "name": "binary-name",
            "type": "Attribute",
        },
    )
    app_id: None | str = field(
        default=None,
        metadata={
            "name": "app-id",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Environment(BindingBase):
    """
    Make a chosen implementation available by setting environment
    variables.

    :ivar name: The name of the environment variable.
    :ivar value: A static value to set the variable to. If this is set
        'insert' must be empty.
    :ivar insert: The relative path of the item within the
        implementation to insert into the variable value. Use "." to
        publish the root directory. If this is set 'value' must be
        empty.
    :ivar mode: Controls how 'insert' or 'value' is added to the
        variable.
    :ivar separator: Overrides the default separator character (":" on
        POSIX and ";" on Windows).
    :ivar default: If the environment variable is not currently set then
        this value is used for prepending or appending.
    """

    class Meta:
        name = "environment"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    insert: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    mode: EnvironmentMode = field(
        default=EnvironmentMode.PREPEND,
        metadata={
            "type": "Attribute",
        },
    )
    separator: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    default: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ExecutableInPath(ExecutableInBinding):
    """
    Make a chosen implementation available as an executable in the search
    PATH.

    :ivar name: The name of the executable (without file extensions).
    """

    class Meta:
        name = "executable-in-path"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ExecutableInVar(ExecutableInBinding):
    """
    Make a chosen implementation available as an executable path in an
    environment variable.

    :ivar name: The name of the environment variable.
    """

    class Meta:
        name = "executable-in-var"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class Overlay(BindingBase):
    """
    Make a chosen implementation available by overlaying it onto another
    part of the file-system.

    :ivar src: The relative path of the directory in the implementation
        to publish. The default is to publish everything.
    :ivar mount_point: The mount point on which src is to appear in the
        filesystem. If missing, '/' (on POSIX) or '%systemdrive%' (on
        Windows) is assumed.
    """

    class Meta:
        name = "overlay"

    src: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    mount_point: None | str = field(
        default=None,
        metadata={
            "name": "mount-point",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PackageImplementation(Element):
    """
    An implementation provided by a distribution-specific package manager
    instead of Zero Install.

    :ivar other_element:
    :ivar package: The name of the package in the distribution-specific
        package manager.
    :ivar distributions: A space-separated list of distribution names
        where the package name applies.
    """

    class Meta:
        name = "package-implementation"

    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    package: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    distributions: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Remove(RecipeStep):
    """
    Removes or moves a file or directory.

    It is an error if the path is outside the implementation.

    :ivar path: The file or directory to be removed relative to the
        implementation root as a Unix-style path.
    """

    class Meta:
        name = "remove"

    path: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class Rename(RecipeStep):
    """
    Renames or moves a file or directory.

    It is an error if the source or destination are outside the
    implementation.

    :ivar source: The source file or directory relative to the
        implementation root as a Unix-style path.
    :ivar dest: The destination file or directory relative to the
        implementation root as a Unix-style path.
    """

    class Meta:
        name = "rename"

    source: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    dest: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class Restriction(RestrictionBase):
    """
    A reference to an interface that is restricted to specific versions
    when used.

    :ivar version: Restricts the versions of an implementation that are
        allowed without creating a dependency on the implementation if
        its was not already chosen.
    :ivar other_element:
    """

    class Meta:
        name = "restriction"

    version: list[Constraint] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class Archive(DownloadRetrievalMethod):
    """
    Retrieves an implementation by downloading and extracting an archive.

    :ivar type_value: The type of the archive as a MIME type. If
        missing, the type is guessed from the extension on the
        'Location' attribute. This value is case-insensitive.
    :ivar start_offset: The number of bytes at the beginning of the file
        which should be ignored. The value in the size attribute does
        not include the skipped bytes. This is useful for some self-
        extracting archives which are made up of a shell script followed
        by a normal archive in a single file.
    :ivar extract: The subdirectory inside the archive to extract; unset
        or empty for entire archive.
    :ivar dest: The directory to extract into relative to the
        implementation root as a Unix-style path; unset or empty for
        top-level.
    """

    class Meta:
        name = "archive"

    type_value: None | str = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    start_offset: None | int = field(
        default=None,
        metadata={
            "name": "start-offset",
            "type": "Attribute",
        },
    )
    extract: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dest: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Dependency(RestrictionBase):
    """
    A reference to an interface that is required as dependency.

    :ivar version: Restricts the versions that are allowed.
    :ivar binding:
    :ivar environment:
    :ivar overlay:
    :ivar executable_in_var:
    :ivar executable_in_path:
    :ivar other_element:
    :ivar importance: Controls how important this dependency is (i.e.
        whether ignoring it is an option).
    :ivar use: This can be used to indicate that this dependency is only
        needed in some cases. Deprecated; use &lt;command&gt;s instead.
    """

    class Meta:
        name = "dependency"

    version: list[Constraint] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    binding: list[Binding] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    environment: list[Environment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    overlay: list[Overlay] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_var: list[ExecutableInVar] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-var",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_path: list[ExecutableInPath] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-path",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    importance: Importance = field(
        default=Importance.ESSENTIAL,
        metadata={
            "type": "Attribute",
        },
    )
    use: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class File(DownloadRetrievalMethod):
    """
    Retrieves an implementation by downloading a single file.

    :ivar dest: The file's target path relative to the implementation
        root as a Unix-style path.
    :ivar executable:
    """

    class Meta:
        name = "file"

    dest: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    executable: None | bool = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Runner(RestrictionBase):
    """
    A special kind of dependency: the program that is used to run this one.

    For example, a Python program might specify Python as its runner.

    :ivar version: Restricts the versions that are allowed.
    :ivar binding:
    :ivar environment:
    :ivar overlay:
    :ivar executable_in_var:
    :ivar executable_in_path:
    :ivar arg: A single command-line argument to be passed to the runner
        before the path of the implementation. Will be automatically
        escaped to allow proper concatenation of multiple arguments
        containing spaces.
    :ivar for_each:
    :ivar other_element:
    :ivar command: The name of the command in the interface to use.
    """

    class Meta:
        name = "runner"

    version: list[Constraint] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    binding: list[Binding] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    environment: list[Environment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    overlay: list[Overlay] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_var: list[ExecutableInVar] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-var",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_path: list[ExecutableInPath] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-path",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    arg: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    for_each: list[ForEachArg] = field(
        default_factory=list,
        metadata={
            "name": "for-each",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    command: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Command(FeedElement):
    """
    A Command says how to run an implementation as a program.

    :ivar arg: A single command-line argument to be passed to an
        implementation executable. Will be automatically escaped to
        allow proper concatenation of multiple arguments containing
        spaces.
    :ivar for_each:
    :ivar binding:
    :ivar environment:
    :ivar overlay:
    :ivar executable_in_var:
    :ivar executable_in_path:
    :ivar requires:
    :ivar restricts:
    :ivar working_dir:
    :ivar runner:
    :ivar other_element:
    :ivar name: The name of the command.
    :ivar path: The relative path of an executable inside the
        implementation that should be executed to run this command.
    """

    class Meta:
        name = "command"

    arg: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    for_each: list[ForEachArg] = field(
        default_factory=list,
        metadata={
            "name": "for-each",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    binding: list[Binding] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    environment: list[Environment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    overlay: list[Overlay] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_var: list[ExecutableInVar] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-var",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_path: list[ExecutableInPath] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-path",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    requires: list[Dependency] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    restricts: list[Restriction] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    working_dir: list[WorkingDir] = field(
        default_factory=list,
        metadata={
            "name": "working-dir",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    runner: list[Runner] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    name: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    path: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Recipe(RetrievalMethod):
    """
    Retrieves an implementation by applying a list of recipe steps, such as
    downloading and combining multiple archives.
    """

    class Meta:
        name = "recipe"

    archive: list[Archive] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    file: list[File] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    rename: list[Rename] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    remove: list[Remove] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    copy_from: list[Rename] = field(
        default_factory=list,
        metadata={
            "name": "copy-from",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )


@dataclass(kw_only=True)
class Implementation(Element):
    """
    An implementation is a specific version of an application that can be
    downloaded and executed (e.g.

    Firefox 3.6 for Windows).

    :ivar binding:
    :ivar environment:
    :ivar overlay:
    :ivar executable_in_var:
    :ivar executable_in_path:
    :ivar command:
    :ivar requires:
    :ivar restricts:
    :ivar manifest_digest:
    :ivar recipe:
    :ivar archive:
    :ivar file:
    :ivar other_element:
    :ivar id: A unique identifier for this implementation. Used when
        storing implementation-specific user preferences.
    :ivar local_path: If the feed file is a local file (the interface
        'uri' starts with /) then the local-path attribute may contain
        the pathname of a local directory (either an absolute path or a
        path relative to the directory containing the feed file).
    """

    class Meta:
        name = "implementation"

    binding: list[Binding] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    environment: list[Environment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    overlay: list[Overlay] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_var: list[ExecutableInVar] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-var",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_path: list[ExecutableInPath] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-path",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    command: list[Command] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    requires: list[Dependency] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    restricts: list[Restriction] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    manifest_digest: list[ManifestDigest] = field(
        default_factory=list,
        metadata={
            "name": "manifest-digest",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    recipe: list[Recipe] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    archive: list[Archive] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    file: list[File] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    local_path: None | str = field(
        default=None,
        metadata={
            "name": "local-path",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Group(Element):
    """
    All attributes of a group are inherited by any child groups and
    implementations as defaults, but can be overridden there.

    All dependencies and bindings are inherited (sub-groups may add more
    dependencies and bindings to the list, but cannot remove any).
    """

    class Meta:
        name = "group"

    binding: list[Binding] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    environment: list[Environment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    overlay: list[Overlay] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_var: list[ExecutableInVar] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-var",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    executable_in_path: list[ExecutableInPath] = field(
        default_factory=list,
        metadata={
            "name": "executable-in-path",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    command: list[Command] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    requires: list[Dependency] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    restricts: list[Restriction] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    implementation: list[Implementation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    package_implementation: list[PackageImplementation] = field(
        default_factory=list,
        metadata={
            "name": "package-implementation",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    group: list[Group] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class Feed(FeedElement):
    """
    A feed/interface contains all the information required to download and
    execute an application.

    It is usually downloaded and updated from a specific URI but may also
    be a local file. Feeds downloaded from remote locations are protected
    from tampering by a OpenPGP signature.

    :ivar name: A short name to identify the feed or program (e.g.
        "Foo"). Required!
    :ivar summary: Short one-line description; the first word should not
        be upper-case unless it is a proper noun (e.g. "cures all
        ills"). Required!
    :ivar description: Full description, which can be several paragraphs
        long.
    :ivar publisher: The publisher (company or organization) of the
        program.
    :ivar homepage: The URL of a web-page describing feed or program in
        more detail.
    :ivar icon: Zero or more icons representing the application. Used in
        the Catalog GUI as well as for desktop icons, menu entries,
        etc..
    :ivar category:
    :ivar needs_terminal: If present, this element indicates that the
        program requires a terminal in order to run. Graphical launchers
        should therefore run this program in a suitable terminal
        emulator.
    :ivar feed: A linked feed that contains more implementations of this
        feed's interface. Is treated by the solver as if it were part of
        the main feed.
    :ivar feed_for: The implementations in this feed are implementations
        of the given interface. This is used when adding a third-party
        feed.
    :ivar replaced_by: This interface of the feed has been replaced by
        the given interface. Any references to the old URI should be
        updated to use the new one.
    :ivar implementation:
    :ivar package_implementation:
    :ivar group:
    :ivar entry_point:
    :ivar other_element:
    :ivar min_injector_version: This attribute gives the oldest version
        of the injector that can read this file. Older versions will
        tell the user to upgrade if they are asked to read the file.
        Versions prior to 0.20 do not perform this check, however. If
        the attribute is not present, the file can be read by all
        versions.
    :ivar uri: This attribute is only needed for remote feeds (fetched
        via HTTP). The value must exactly match the expected URL, to
        prevent an attacker replacing one correctly-signed feed with
        another (e.g., returning a feed for the shred program when the
        user asked for the backup program).
    """

    class Meta:
        name = "feed"

    name: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    summary: list[LocalizableString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    description: list[LocalizableString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    publisher: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    homepage: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    icon: list[Icon] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    category: list[Category] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    needs_terminal: list[str] = field(
        default_factory=list,
        metadata={
            "name": "needs-terminal",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    feed: list[FeedReference] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    feed_for: list[InterfaceReference] = field(
        default_factory=list,
        metadata={
            "name": "feed-for",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    replaced_by: list[InterfaceReference] = field(
        default_factory=list,
        metadata={
            "name": "replaced-by",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    implementation: list[Implementation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    package_implementation: list[PackageImplementation] = field(
        default_factory=list,
        metadata={
            "name": "package-implementation",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    group: list[Group] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    entry_point: list[EntryPoint] = field(
        default_factory=list,
        metadata={
            "name": "entry-point",
            "type": "Element",
            "namespace": "http://zero-install.sourceforge.net/2004/injector/interface",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    min_injector_version: None | str = field(
        default=None,
        metadata={
            "name": "min-injector-version",
            "type": "Attribute",
        },
    )
    uri: None | str = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Interface(Feed):
    class Meta:
        name = "interface"
        namespace = (
            "http://zero-install.sourceforge.net/2004/injector/interface"
        )
