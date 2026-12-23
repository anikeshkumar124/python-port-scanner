# Python Port Scanner

A small concurrent TCP connect scanner using only the standard library.

> Scan only machines you own or have written permission to test.

## Run
```sh
python scanner.py 127.0.0.1 -p 22,80,8000-8010
```

## Test
```sh
python -m unittest
```
