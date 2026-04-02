# speak

A command-line text-to-speech tool powered by [Kokoro](https://github.com/hexgrad/kokoro). Pipe text via stdin and hear it spoken aloud.

## Usage

```sh
echo "Hello, world!" | ./main.py
```

## Requirements

- Python 3.11+
- [uv](https://github.com/astral-sh/uv)

Dependencies (`kokoro`, `sounddevice`) are managed automatically via `uv`.
