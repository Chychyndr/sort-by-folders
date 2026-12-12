# Sort by Folders

A small Python script that sorts files in a selected folder by type.

## What it does

The script creates folders for common file types and moves files into them:

- `photo`
- `video`
- `music`
- `docs`
- `archives`
- `code`
- `executables`
- `other`

If a file with the same name already exists, the script keeps both files by adding a number to the new filename.

## Requirements

- Python 3.12+
- uv

No external Python packages are required.

## How to run

```bash
uv run python main.py
```

Then enter the path to the folder you want to sort.

Example:

```text
Enter the path to the folder: C:\Users\User\Downloads
```

## Note

The script moves files, so test it on a small folder first.

## License

[MIT](LICENSE)
