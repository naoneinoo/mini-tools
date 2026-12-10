# mini-tools

Kumpulan tool CLI kecil (Python) untuk latihan.

## Tools

- `tools/passgen.py` — buat password acak
- `tools/hash_text.py` — hitung hash (sha256/md5) dari teks
- `tools/base64_tool.py` — encode/decode base64

## Pakai

```bash
python tools/passgen.py 16
python tools/hash_text.py "hello"
python tools/base64_tool.py encode "hello"
python tools/base64_tool.py decode "aGVsbG8="
```
