# Markdown Cleaner

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Markdown Cleaner is a fast, lightweight developer utility to automatically sanitize and format Markdown files. It removes trailing whitespaces, enforces consistent heading spacing, ensures a single trailing newline, and strips out unnecessary empty lines.

## 🌟 Features

- **Whitespace Removal**: Strips trailing whitespace from every line.
- **Heading Formatting**: Ensures heading hashes (`#`) are separated from text by exactly one space.
- **Empty Line Reduction**: Collapses consecutive empty lines into a single empty line.
- **EOF Newline**: Enforces exactly one newline at the end of the file.
- **In-place Editing**: Modifies files directly.

## 🚀 Installation

Ensure you have Python 3.8+ installed. You can install or run the utility locally:

```bash
# Clone the repository
git clone https://github.com/gbvk312/markdown-cleaner.git
cd markdown-cleaner

# Install the package locally
pip install .
```

## 🛠 Usage

Clean a specific markdown file:

```bash
markdown-cleaner path/to/your/document.md
```

Clean multiple files:

```bash
markdown-cleaner docs/intro.md README.md
```

*Note: Changes are applied directly to the files. Ensure your files are tracked by Git before processing.*

## 🗺 Roadmap

- [ ] Add support for processing entire directories recursively.
- [ ] Add a `--dry-run` flag to preview changes without modifying files.
- [ ] Add customizable config via `.markdown-cleaner.toml`.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
