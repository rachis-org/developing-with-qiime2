[![Jupyter Book Badge](https://jupyterbook.org/badge.svg)](https://develop.rachis.org)

The canonical URL for *Developing with `rachis`* is https://develop.rachis.org.

This repository contains the source for *Developing with `rachis`*. 📖

# Building this documentation

1. Clone the repository and change to its top-level directory:

```bash
git clone https://github.com/rachis-org/developing-with-qiime2.git
cd developing-with-qiime2
```

2. Create the book's build environment:

```bash
__DWQ2_ENV_NAME=dwq2-$(date "+%Y-%m-%d")
conda env create -n $__DWQ2_ENV_NAME --file ./environment-files/readthedocs.yml
conda activate $__DWQ2_ENV_NAME
```

3. Build the book.

```bash
make html
```

4. View the result.

Open `book/_build/html/index.html` in a web browser.
