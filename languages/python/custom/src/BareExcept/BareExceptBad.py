def parse_int(s: str) -> int:
    try:
        return int(s)
    except:  # BAD: Catches all exceptions including system exits
        return 0

def read_config(filename):
    try:
        with open(filename) as f:
            return f.read()
    except:  # BAD: Catches all exceptions, even KeyboardInterrupt
        return None
