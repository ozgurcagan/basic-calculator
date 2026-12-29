# Hesap Makinesi

A small calculator made with Python and Tkinter. The window text is in Turkish.

<img src="docs/calculator.png" width="240" alt="Calculator window showing (12+8)*2.5">

```bash
python hesapmakinesi.py
```

It needs Python 3.8 or newer with Tkinter, which comes with the standard Windows installer. There is nothing else to install.

- Four operations, decimals and parentheses
- Works with the buttons or the keyboard: Enter calculates, Backspace deletes, Esc clears
- Only numbers and the four operations are accepted. It doesn't use `eval`, so typed text is never run as code

## Tests

```bash
python -m unittest
```
