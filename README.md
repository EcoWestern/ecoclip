# ecoclip

A tiny cross-platform clipboard helper.

- `ecoclip copy` reads stdin → clipboard
- `ecoclip paste` prints clipboard → stdout

It uses native OS clipboard commands:
- macOS: `pbcopy` / `pbpaste`
- Windows: PowerShell `Set-Clipboard` / `Get-Clipboard`
- Linux: tries `xclip` then `xsel` (install one of them)

## Install

```bash
pip install .
```

## Usage

Copy:

```bash
echo "hello" | ecoclip copy
```

Paste:

```bash
ecoclip paste
```

## License

MIT (see LICENSE).
