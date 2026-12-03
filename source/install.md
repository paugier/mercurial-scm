# Installation

Mercurial is written in Python, C and Rust with platform independence in mind. As a
result, Mercurial is available on [Microsoft Windows], [GNU/Linux], [macOS],
[Solaris 11 Express] and others. You can either download a binary package for the system
of your choice or build from [source](https://www.mercurial-scm.org/release).

For those looking for the utmost performance, a growing part of Mercurial is being
written in Rust. For more information, see [](./help/topics/rust.rst).

Windows users are likely to enjoy the [TortoiseHg] GUI the most, which integrates
Mercurial directly into File Explorer.

Packages for common Linux and BSD distributions can be installed from the system specific
repositories:

`````{tab-set}
````{tab-item} Debian/Ubuntu
```sh
apt install mercurial
```
````


````{tab-item} Fedora
```sh
dnf install mercurial
```
````

````{tab-item} Rocky Linux
Add the rpm repository to install the latest Mercurial version.

Either use the config manager:
```sh
yum install yum-utils
yum-config-manager --add-repo https://www.mercurial-scm.org/release/mercurial.repo
```

Or configure the repo manually in `/etc/yum.repos.d/mercurial.repo`:
```sh
curl -LsSf https://www.mercurial-scm.org/release/mercurial.repo > /etc/yum.repos.d/mercurial.repo
yum makecache
```

Then install
```sh
yum install mercurial
```
````


````{tab-item} Arch Linux
```sh
pacman -S mercurial
```
````


````{tab-item} Gentoo
```sh
emerge mercurial
```
````


````{tab-item} macOS (Homebrew)
```sh
brew install mercurial
```
````


````{tab-item} FreeBSD
Binary packages can be installed using `pkg`:
```sh
pkg install mercurial
```

Alternatively, you can install from source via the ports collection:
```sh
cd /usr/ports/devel/mercurial
make install
```
````


````{tab-item} Windows (Mercurial)
<span id="windows-badge-marker"></span>
Using the `winget` package manager:
```sh
winget install Mercurial.Mercurial -e
```

Or download from the [list of binary releases](https://www.mercurial-scm.org/release/windows/).
````


````{tab-item} Windows (TortoiseHg)
<span id="tortoisehg-badge-marker"></span>
Using the `winget` package manager:
```sh
winget install TortoiseHg.TortoiseHg -e

```

Or download from the [list of binary releases](https://www.mercurial-scm.org/release/tortoisehg/windows/).
````
`````

```{note}
If you want to build Mercurial from source, you still need `hg` installed, but not system-wide: your system Python
needs to **not** have Mercurial installed. Use one of the methods below to install Mercurial instead.
```

Mercurial is available on PyPI as wheels and sdist, so one can install the last stable
version with any PyPI front-ends (like [UV], [pipx], [pip], ...):

`````{tab-set}
````{tab-item} UV
```sh
uv tool install mercurial
```
````


````{tab-item} pipx
```sh
pipx install mercurial
```
```{note}
On Debian/Ubuntu, make sure your `pipx` install matches your Python and pip installs: for instance if you used `apt` to
install Python, also use it to for `pipx` and `pip`.
```
````


````{tab-item} pip
```sh
pip install mercurial
```
````
`````

Finally, the Mercurial [conda-forge] package can be installed as a global tool with
[Miniforge] or [Pixi]:

`````{tab-set}
````{tab-item} Miniforge
```sh
conda activate base
pip install conda-app
conda-app install mercurial
```
````


````{tab-item} Pixi
```sh
pixi global install mercurial
```
````
`````

## Installing Third Party Extensions

Some third party extensions are available on PyPI (usually with a `hg-` prefix in the
name).

`````{tab-set}
````{tab-item} UV
```sh
uv tool install mercurial --with hg-evolve --with hg-git
```
````

````{tab-item} pipx
```sh
pipx inject mercurial hg-evolve hg-git
```
````
`````

Extensions installed that way will still need to be enabled from the configuration.

[conda-forge]: https://conda-forge.org/
[gnu/linux]: https://kernel.org/
[macos]: http://www.apple.com/
[microsoft windows]: http://www.microsoft.com/windows
[miniforge]: https://github.com/conda-forge/miniforge
[pip]: https://pip.pypa.io
[pipx]: https://pipx.pypa.io
[pixi]: https://pixi.prefix.dev/
[solaris 11 express]: http://oracle.com/solaris
[tortoisehg]: https://tortoisehg.bitbucket.io/
[uv]: https://docs.astral.sh/uv
