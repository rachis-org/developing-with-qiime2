(setup-dev-environment)=
# Set up your development environment

This how-to guide describes how to install and set up a [`rachis`](https://rachis.org) development environment.
The development environment you create will be suitable for creating new or contributing to existing [`rachis`](https://news.rachis.org/en/latest/glossary/#term-rachis) plugins or interfaces, or contributing to the development of `rachis`.

```{warning}
`rachis` support for Windows is restricted to Windows Subsystem for Linux (WSL).
Our team doesn't have much experience developing `rachis` in the context of Windows.
If you're comfortable with creating development environments with WSL, we expect that it should work just fine.
If you expect that you might need help setting up your development environment, we'll be able to provide better assistance if you're developing on a Linux or macOS system.
```

## Install Prerequisites

[Miniforge](https://github.com/conda-forge/miniforge) provides the ``conda`` environment and package manager, and is the recommended way to install `rachis`.
Follow the instructions for downloading and installing Miniforge.

After installing and opening a new terminal, make sure you're running the latest version of ``conda``:

```bash
conda update conda
```

## Install the latest development version of the `rachis` "Tiny Distribution" and activate its environment

The `rachis` "Tiny Distribution" is a minimal set of `rachis` functionality for building and using plugins through the `rachis` command line, and is intended for use by developers who want a minimal `rachis` environment to work in.

```{note}
We recommend starting your development with the "Tiny Distribution", unless you specifically need plugins that are installed in other rachis distributions, such as the [QIIME 2](https://qiime2.org) Distribution or [MOSHPIT](https://moshpit.qiime2.org) (previously known as the Metagenome Distribution), in which case see [](other-distros).
```

```{note}
The commands on this page add the current date to the conda environment names, which can be helpful for managing development environments.
`rachis` keeps track of the versions of all dependencies in data provenance (including specific git commits for packages in the `rachis` ecosystem) so that information -- not the conda environment name -- is the definitive source of specific versions that were used to generate a result.
Things change relatively quickly with development environments, so it doesn't hurt to remove old ones and create new ones regularly (e.g., every few weeks).
```


`````{tab-set}
````{tab-item} macOS (x86_64)
```bash
__RACHISDEV_ENV_NAME=tiny-dev-$(date "+%Y-%m-%d")
conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-tiny-osx-64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
```
````

````{tab-item} Linux (x86_64)
```bash
__RACHISDEV_ENV_NAME=tiny-dev-$(date "+%Y-%m-%d")
conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-tiny-linux-64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
```
````

````{tab-item} macOS (ARM64)
```bash
__RACHISDEV_ENV_NAME=tiny-dev-$(date "+%Y-%m-%d")
conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-tiny-osx-arm64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
```
````
`````

## Test your new environment

After activating your new environment, you can test it by running:

```bash
rachis info
```

You should see something like the following, though the version numbers you'll see will be different:

```
System versions
Python version: 3.12.16
Parsl version: 2026.2.23
rachis release: 2027.1
rachis version: 2027.1.0.dev0+28.g0b22992
rachis-cli version: 2027.1.0.dev0+3.g546881c

Installed plugins
metadata: 2027.1.0.dev0
types: 2027.1.0.dev0+1.g9cc49b9

Application config directory
/opt/conda/envs/tiny-dev-2026-12-02/var/rachis_cli

Config
Config Source: /opt/conda/envs/tiny-dev-2026-12-02/etc/qiime2_config.toml

Getting help
To find help and learning resources, visit https://qiime2.org.
To get help with configuring and/or understanding rachis parallelization, visit https://use.qiime2.org/en/stable/references/parallel-configuration.html
```

The versions listed here, for `rachis`, rachis-cli, q2-types, and q2-metadata are development versions as defined by [versioneer](https://github.com/python-versioneer/python-versioneer), and these indicate that you're working in a `rachis` development environment (as opposed to working with a specific release version of `rachis`).

At this stage you should now have a working development environment - time to start hacking!

## Next steps

### Building your first plugin

If you're creating your first plugin, you can now move on to [](plugin-tutorial-intro).

### Contributing to existing plugins
If you want to make changes to `rachis`, [rachis-cli](https://news.rachis.org/en/latest/glossary/#term-rachis-cli), or any existing plugins, follow these steps (for the sake of this example, we will focus on the example of contributing to developing ``q2-types``):

```bash
# Grab the package source from the relevant source repository.
git clone https://github.com/qiime2/q2-types
cd q2-types

# Install any additional build-time dependencies needed for this project.
# Check ci/recipe/meta.yaml in any QIIME 2 repository under the QIIME 2 GitHub
# organization for build or test requirements. For example, see
# https://github.com/qiime2/q2-types/blob/dev/ci/recipe/meta.yaml
conda install pytest flake8

# Install local source in "development mode", and build any package assets.
make dev

# Run package tests to ensure that everything is okay.
make test
```

(other-distros)=
## Installing other `rachis` distributions

### qiime2 (previously known as the *Amplicon distribution*)

`````{tab-set}
````{tab-item} macOS (x86_64)
```bash
__RACHISDEV_ENV_NAME=qiime2-dev-$(date "+%Y-%m-%d")
conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-qiime2-osx-64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
```
````

````{tab-item} Linux (x86_64)
```bash
__RACHISDEV_ENV_NAME=qiime2-dev-$(date "+%Y-%m-%d")
conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-qiime2-linux-64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
```
````

````{tab-item} macOS (Apple Silicon)
```bash
__RACHISDEV_ENV_NAME=qiime2-dev-$(date "+%Y-%m-%d")
CONDA_SUBDIR=osx-64 conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-qiime2-osx-64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
conda config --env --set subdir osx-64
```
````
`````

### MOSHPIT (previously known as the *Metagenome distribution*)

`````{tab-set}
````{tab-item} Linux (x86_64)
```bash
__RACHISDEV_ENV_NAME=moshpit-dev-$(date "+%Y-%m-%d")
conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-moshpit-linux-64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
```
````
`````

### pathogenome

`````{tab-set}
````{tab-item} Linux (x86_64)
```bash
__RACHISDEV_ENV_NAME=pathogenome-dev-$(date "+%Y-%m-%d")
conda env create -n $__RACHISDEV_ENV_NAME --file https://raw.githubusercontent.com/qiime2/distributions/dev/latest/passed/rachis-pathogenome-linux-64-conda.yml
conda activate $__RACHISDEV_ENV_NAME
```
````
`````
