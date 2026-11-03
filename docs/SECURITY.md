No known security vulnerabilities have been reported in CixerLab to date.

If CixerLab parses user-supplied strings using SymPy’s `parse_expr()`, do not use this functionality with untrusted input. SymPy documents that `parse_expr()` uses Python’s `eval()`. Applications that process untrusted expressions should use appropriate input validation and a parser designed for that use case.

To report a suspected vulnerability in CixerLab, please use GitHub’s private vulnerability reporting feature or contact the maintainer.